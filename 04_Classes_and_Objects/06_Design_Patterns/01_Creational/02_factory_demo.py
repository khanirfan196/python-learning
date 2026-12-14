class EmailNotifier:
    def send(self, msg):
        return f"Email sent: {msg}"


class SMSNotifier:
    def send(self, msg):
        return f"SMS sent: {msg}"


class NotifierFactory:
    @staticmethod
    def create(channel):
        if channel == "email":
            return EmailNotifier()
        if channel == "sms":
            return SMSNotifier()
        raise ValueError("Unsupported channel")


# Main code stays clean—it just asks the factory for a working object
notifier = NotifierFactory.create("sms")
print(notifier.send("Code: 4829"))  # Email or SMS works identically here