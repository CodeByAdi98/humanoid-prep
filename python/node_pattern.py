class MessageBus:
    def __init__(self):
        self.subscribers = {}

    def subscribe(self, topic, callback):
        if topic not in self.subscribers:
            self.subscribers[topic] = []
        self.subscribers[topic].append(callback)

    def publish(self, topic, message):
        for callback in self.subscribers.get(topic, []):
            callback(message)


class BaseNode:
    def __init__(self, name, bus):
        self.name = name     # this node's name
        self.bus = bus       # the bus it talks over


class JointSensor(BaseNode):
    def read_and_publish(self, angle):
        self.bus.publish("joint_angle", angle)


class LimitMonitor(BaseNode):
    def __init__(self, name, bus):
        super().__init__(name, bus)
        self.bus.subscribe("joint_angle", self.warn)
        self.bus.subscribe("joint_angle", self.log)

    def warn(self, angle):
        if not 0 <= angle <= 135:
            print(f"{self.name}: WARNING, angle {angle}° out of range")


    def log(self, angle):
        print(f"{self.name}: logged {angle}°")

if __name__ == "__main__":
    bus = MessageBus()
    sensor  = JointSensor("elbow_sensor", bus)
    monitor = LimitMonitor("elbow_monitor", bus)   # subscribes itself on creation
    safety = LimitMonitor("safety_monitor", bus)

    sensor.read_and_publish(150)