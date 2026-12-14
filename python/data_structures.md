# Why each data structure fits

**`joint_data` is a dict** because the script looks up each joint's limits by its name. `joint_data["elbow"]` goes straight to the elbow's limits without searching through all of them. Joint names are unique, which suits dict keys, since a key can't repeat.

**Each pair of limits is a tuple** because limits are fixed facts about the joint and shouldn't change while the program runs. A tuple is immutable, so nothing can change, append to or reorder the pair by accident. It also makes the shape clear: always exactly two values, min first and max second.

**The narrow joints are collected in a set** because I only care *whether* a joint is narrow, not about order or position. A set ignores duplicates automatically and answers `"wrist" in narrow` directly. Sets have no order of their own, so I use `sorted()` when printing them.

**A list would be the better choice** for a log of joint-angle readings recorded every 10 ms. The order matters (it's time order), the log grows with every new reading (`append`), and the same value can appear many times, all of which a list handles and a set or dict doesn't.