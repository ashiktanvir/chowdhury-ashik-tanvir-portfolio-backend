from rest_framework.throttling import AnonRateThrottle


class CommentRateThrottle(AnonRateThrottle):
    scope = "comments"
class ContactMessageRateThrottle(AnonRateThrottle):
    scope = "contact_messages"
class ContactMessageRateThrottle(AnonRateThrottle):
    scope = "contact_messages"    