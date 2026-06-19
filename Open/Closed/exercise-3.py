# # OCP Challenge #3 — Notification System

# from abc import ABC, abstractmethod

# class NotificationType(ABC):
#     @abstractmethod
#     def msg(self):
#         pass

        
# class EmailNotification(NotificationType):
#     def msg(self):
#         print("Sending Email:")
#         print("Your order has been shipped.")



# class SMSNotification(NotificationType):
#     def msg(self):
#         print("Sending SMS:")
#         print("Your order has been shipped.")



# class PushNotification(NotificationType):
#     def msg(self):
#         print("Sending Email:")
#         print("Your order has been shipped.")



# class SendMessage():
#     def send(self, notification_type: NotificationType):
#         return notification_type.msg()





# notification = EmailNotification()
# manager = SendMessage()
# manager.send(notification)





# CHATGPT METHOD


from abc import ABC, abstractmethod


class Notification(ABC):
    def __init__(self, message: str):
        self.message = message

    @abstractmethod
    def send(self):
        pass


class EmailNotification(Notification):
    def send(self):
        print("Sending Email:")
        print(self.message)


class SMSNotification(Notification):
    def send(self):
        print("Sending SMS:")
        print(self.message)


class PushNotification(Notification):
    def send(self):
        print("Sending Push Notification:")
        print(self.message)


class NotificationSender:
    def send(self, notification: Notification):
        notification.send()


# ---- Usage ----
message = "Your order has been shipped."

email = EmailNotification(message)
sms = SMSNotification(message)
push = PushNotification(message)

sender = NotificationSender()

sender.send(email)
sender.send(sms)
sender.send(push)