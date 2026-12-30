# Day 8 · Inheritance and callbacks
Learned the pieces 22 Dec; built and understood 28–29 Dec.

## What I built
`python/node_pattern.py` — a hand-built model of how ROS 2 nodes talk:
- MessageBus: keeps a list of subscribers per topic, and delivers messages to them
- BaseNode: the shared parent — holds every node's name and bus
- JointSensor (a publisher, child of BaseNode): publishes an angle on a topic
- LimitMonitor (a subscriber, child of BaseNode): subscribes ITSELF on creation,
  and reacts with warn + log
One publish on "joint_angle" reached every monitor that had subscribed itself.

## Things to remember (plain words)

### 1. Callback
A function you hand to other code (no brackets), to be run later by that code.
No brackets = hand over the function. Brackets = run it now.

### 2. Publish / subscribe
The publisher just calls bus.publish(...). The BUS (the middleman) loops its
subscriber list and calls each one. Publisher and subscriber never touch directly.
"Receiving a message" = the bus calling your function. Functions don't run themselves.

### 3. Inheritance = common in the parent, special in the child
The parent holds what ALL children share (name, bus). Each child adds only what's
unique to it. A child writes its own __init__ ONLY if it has extra setup, and starts
it with super().__init__(...) so the parent's part still runs.
- JointSensor: no extra setup → no __init__, just adds a method.
- LimitMonitor: extra setup (subscribe itself) → own __init__ + super() + warn/log.

### 4. self.warn is MY OWN method
self = this object. self.warn = this object's own warn. A node subscribes its own
methods (self.warn) so it sets itself up, instead of outside code doing it.

### 5. Method order inside a class doesn't matter
A class is fully built before any object is made, so __init__ can use self.warn
even though warn is written below it.

### 6. One file now, many files in real projects
We kept everything in one file to see it whole. Real projects put one class per file
and link them with import (recipe 7). Same classes, same behaviour, just split.

## How it went (honest)
- Reproduced the whole MessageBus from the recipe at the start — something I doubted
  I could do the day before.
- Did both Block 2 changes independently (found a cleaner check: not 0 <= angle <= 135).
- Built the full node system myself and it ran first time.
- Got there by asking a lot of deep questions until each piece was solid — slow, but
  the understanding is real this time (unlike the SerialArm struggle).
- Still can't assemble an integrated build from blank; I lean on the given pieces and
  the recipes. That's expected after first exposure.

## Self-rating (Move on = alone with recipes · Revise = needed the reference/guidance)
- Callbacks (hand a function over, call later): Move on
- Publish/subscribe idea: Move on
- Inheritance (parent common, child adds, super): Revise (clear now; needed many passes)
- Building the integrated node system: Revise (built it, but with the pieces given)

## Why it matters for the job
This is the ROS 2 node pattern by hand. On Day 9 it becomes the real thing: a class
that inherits from ROS 2's built-in Node, with the framework providing the bus (DDS).
