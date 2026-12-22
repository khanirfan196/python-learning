class PlainMessage:
    def __init__(self, text):
        self.text = text

    def send(self):
        return self.text


class UppercaseDecorator:
    def __init__(self, wrapped_msg):
        self.wrapped_msg = wrapped_msg

    def send(self):
        return self.wrapped_msg.send().upper()


class ExclamationDecorator:
    def __init__(self, wrapped_msg):
        self.wrapped_msg = wrapped_msg

    def send(self):
        return self.wrapped_msg.send() + "!!!"


# Stack layers dynamically around the base object
msg = ExclamationDecorator(UppercaseDecorator(PlainMessage("hello")))
print(msg.send())  # HELLO!!!