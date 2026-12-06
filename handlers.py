class BaseHandler:
    def handle(self, update, context):
        user = update.effective_user.username
        print(f"[LOG] @{user}-дан хабарлама")     


class CommandHandler(BaseHandler):
    def handle(self, update, context):
        super().handle(update, context)         
        print("[CMD] команданы өңдеп жатырмын")      


class TextHandler(BaseHandler):
    def handle(self, update, context):
        super().handle(update, context)
        print("[TXT] кәдімгі мәтінді өңдеп жатырмын")