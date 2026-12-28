# ── 1. The message system: keeps the Contacts list, delivers messages ──
class MessageBus:
    def __init__(self):
        self.subscribers = {}      # Contacts: topic name -> list of reactions

    def subscribe(self, topic, callback):
        if topic not in self.subscribers:
            self.subscribers[topic] = []
        self.subscribers[topic].append(callback)

    def publish(self, topic, message):
        for callback in self.subscribers.get(topic, []):
            callback(message)


# ── 2. A subscriber: watches a joint, reacts when told an angle ──
class LimitMonitor:
    def __init__(self, name):
        self.name = name

    def warn(self, angle):
        print(f"{self.name}: WARNING, angle {angle}° out of range")

    def log(self, angle):
        print(f"{self.name}: logged {angle}°")


# ── 3. Use it ──
if __name__ == "__main__":
    bus = MessageBus()
    monitor = LimitMonitor("elbow")

    bus.subscribe("joint_angle", monitor.warn)
    bus.subscribe("joint_angle", monitor.log)

    bus.publish("joint_angle", 150)