class YouTubeChannel:
    def __init__(self, name):
        self.name = name
        self.subscribers = 0

    def subscribe(self):
        self.subscribers += 1
        print(f"Thanks for subscribing! Total: {self.subscribers}")

    def unsubscribe(self):
        if self.subscribers > 0:
            self.subscribers -= 1
        print(f"Total: {self.subscribers}")

    def show(self):
        print(f"{self.name} has {self.subscribers} subscribers")


# Test the class
codebasics = YouTubeChannel("codebasics")

codebasics.subscribe()
codebasics.subscribe()
codebasics.subscribe()

codebasics.unsubscribe()

codebasics.show()