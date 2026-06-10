import ssl
import socket

hostname = input("Enter Website Domain (e.g., google.com): ")

try:
    context = ssl.create_default_context()

    with socket.create_connection((hostname, 443)) as sock:
        with context.wrap_socket(sock, server_hostname=hostname) as ssock:
            certificate = ssock.getpeercert()

    print("\nSSL Certificate Information")
    print("-" * 40)

    print("Issued To:")
    print(certificate['subject'])

    print("\nIssued By:")
    print(certificate['issuer'])

    print("\nValid From:")
    print(certificate['notBefore'])

    print("\nValid Until:")
    print(certificate['notAfter'])

except Exception as e:
    print("Error:", e)