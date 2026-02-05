from warnings import deprecated

@deprecated("Use send_email_v2() instead")
def send_email(to, message):
    # Old implementation
    pass

send_email("bob@example.com", "Hi")
# Shows warning: "send_email is deprecated. Use send_email_v2() instead"
