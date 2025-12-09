# Pub/Sub System Implementation

class PubSubBroker:
    def __init__(self):
        # Dictionary to store topics and their subscribers
        self.topics = {}

    def subscribe(self, topic, subscriber):
        # If topic does not exist, create it
        if topic not in self.topics:
            self.topics[topic] = []

        # Add the subscriber to the topic’s list
        self.topics[topic].append(subscriber)
        print(f"{subscriber.name} subscribed to topic '{topic}'")

    def publish(self, topic, message):
        print(f"\nPublisher sent message to topic '{topic}': {message}")

        # If no one subscribed to this topic: ignore
        if topic not in self.topics:
            print("No subscribers for this topic.")
            return

        # Deliver message to all subscribers
        for subscriber in self.topics[topic]:
            subscriber.receive(message)



class Subscriber:
    def __init__(self, name):
        self.name = name
        self.inbox = []

    def receive(self, message):
        print(f"{self.name} received: {message}")
        self.inbox.append(message)



# -----------------------------------------

print("\n\n\n-----------------------------------------\n")

# usage

# Create broker
broker = PubSubBroker()

# Create subscribers
sub1 = Subscriber("Ahmed")
sub2 = Subscriber("Omar")
sub3 = Subscriber("Mona")

# Subscriptions
broker.subscribe("Sports", sub1)
broker.subscribe("Sports", sub2)
broker.subscribe("News", sub1)
broker.subscribe("News", sub3)

# Publishing messages
broker.publish("Sports", "The match starts at 8 PM")
broker.publish("News", "Breaking: New programming language released")
broker.publish("Weather", "It will rain today.")  # No subscribers
