import binascii
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.utils import timezone
from .utils import generate_custom_otp, generate_numeric_otp, encrypt_otp, decrypt_otp
from .models import OTPRecord

# API: generate and return encrypted hex and record id (POST preferred)
def api_generate_otp(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST only"}, status=405)

    # choose custom or numeric (optional param)
    otp_type = request.POST.get("type", "custom")  # "custom" or "numeric"
    otp = generate_custom_otp() if otp_type=="custom" else generate_numeric_otp()

    encrypted_bytes = encrypt_otp(otp)
    encrypted_hex = encrypted_bytes.hex()

    rec = OTPRecord.objects.create(encrypted_hex=encrypted_hex)
    return JsonResponse({"otp_id": rec.id, "encrypted": encrypted_hex})

# API: verify OTP (POST)
def api_verify_otp(request):
    if request.method != "POST":
        return JsonResponse({"error":"POST only"}, status=405)

    encrypted_hex = request.POST.get("encrypted")
    otp_submitted = request.POST.get("otp")

    if not encrypted_hex or not otp_submitted:
        return JsonResponse({"error":"missing fields"}, status=400)

    try:
        rec = OTPRecord.objects.get(encrypted_hex=encrypted_hex)
    except OTPRecord.DoesNotExist:
        return JsonResponse({"status":"invalid", "message":"No such OTP record"}, status=404)

    if rec.is_used:
        return JsonResponse({"status":"invalid", "message":"OTP already used"}, status=400)
    if rec.is_expired():
        return JsonResponse({"status":"expired", "message":"OTP expired"}, status=400)

    try:
        encrypted_bytes = bytes.fromhex(encrypted_hex)
        decrypted = decrypt_otp(encrypted_bytes)
    except Exception as e:
        return JsonResponse({"status":"error", "message":"decryption failed", "details": str(e)}, status=400)

    if decrypted == otp_submitted:
        rec.is_used = True
        rec.save()
        return JsonResponse({"status":"success", "message":"OTP verified"})
    else:
        return JsonResponse({"status":"invalid", "message":"OTP mismatch"}, status=400)

# Web: OTP request page (minimal white design)
def web_request_otp(request):
    if request.method == "POST":
        otp_type = request.POST.get("type","custom")
        # call API internally to generate
        otp = generate_custom_otp() if otp_type=="custom" else generate_numeric_otp()
        encrypted_hex = encrypt_otp(otp).hex()
        rec = OTPRecord.objects.create(encrypted_hex=encrypted_hex)
        # Show encrypted to user (in real system you'd send via SMS/email)
        return render(request, "otp_app/request_result.html", {"encrypted": encrypted_hex, "otp_display": otp})
    return render(request, "otp_app/request.html")

# Web: OTP verify page
def web_verify_otp(request):
    context = {}

    if request.method == "POST":
        encrypted = request.POST.get("encrypted")
        otp = request.POST.get("otp")

        # Check if record exists
        try:
            rec = OTPRecord.objects.get(encrypted_hex=encrypted)
        except OTPRecord.DoesNotExist:
            context = {"status": "invalid", "message": "Record not found"}
            return render(request, "otp_app/verify.html", context)

        # Expired?
        if rec.is_used:
            context = {"status": "invalid", "message": "OTP already used"}
            return render(request, "otp_app/verify.html", context)

        if rec.is_expired():
            context = {"status": "expired", "message": "OTP expired"}
            return render(request, "otp_app/verify.html", context)

        # Decrypt
        try:
            decrypted = decrypt_otp(bytes.fromhex(encrypted))
        except Exception as e:
            context = {"status": "error", "message": f"decryption failed: {e}"}
            return render(request, "otp_app/verify.html", context)

        # Compare
        if decrypted == otp:
            rec.is_used = True
            rec.save()
            context = {"status": "success", "message": "OTP verified successfully!"}
        else:
            context = {"status": "invalid", "message": "OTP mismatch"}

    return render(request, "otp_app/verify.html", context)
