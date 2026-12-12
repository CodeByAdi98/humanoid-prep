# Day 1 · Fri 11 Dec 2026 · Setup, diagnostic, Git

## Weak spots (carry forward)
- Python: names point to objects; `b = a` is not a copy (B1). Top priority, Day 2.
- Git: a commit is a full snapshot, not a diff
- Git: first push needs `-u origin <branch>`; merging happens through a PR on GitHub
- Git: after-merge cleanup (`switch main`, `pull`, `branch -d`)
- Git: recovering a commit made on the wrong branch (understood with the stepper and sandbox; needs a real run)
- Git: undo toolkit (restore, reset, revert, amend): not yet confident
- Git: feature branches and why `main` is locked: not yet clear
- Python: errors stop execution; f-string alignment; slice end index excluded
- ROS 2: `source /opt/ros/jazzy/setup.bash`; `ros2 topic list`; default topics `/parameter_events`, `/rosout`

## Baseline diagnostic: 6.5 / 17
Git 4/8 · Python 1/5 · ROS 2 1.5/4. Under 8, so Day 2 starts slower.

## Done
- Git data model: three places, snapshots, branches as labels, HEAD, merge, remotes
- Undo toolkit, including the wrong-branch recovery (sandbox drill done twice)
- Rebase versus merge: rebase replays my commits on top of the new base, giving new commit IDs
- Learn Git Branching, Remote tab: all 8 levels of "Push & Pull" complete
  (6 at the minimum command count; 5 and 8 with extra commands)
- Installs: moveit, ros-gz, xacro, joint-state-publisher-gui (tf2-tools already present);
  Docker Engine (`hello-world` OK); NVIDIA Container Toolkit connected to Docker
  (`nvidia-smi` inside a container OK); uv 0.13.14. About 100 GB free.

## Not done, carried forward
- G2 URDF search (stretch) → not started

## Found in the repo (hidden progress)
- Week 1 deliverable was already complete in Sep 2026: PR #1 `week-01-git` merged, README, .gitignore, logs/, remote connected
- Week 2 days 1 to 4 Python and shell exercises exist in `week-02/`, but the diagnostic shows they need recall, not first-time learning

## Time
Focused: about 4.5 h. Started 10:30, stopped 19:50.
Lost time: long breaks and distraction in the afternoon.

## Self-rating against the gate rules
- Git concepts: Move on for branching, remotes, merge vs rebase · Revise for undoing and feature branches
- Git commands from memory: Revise (PR cycle 4/8 in the diagnostic; retest in today's PR)

## In my own words
I feel more confident working with remotes, and have a better picture of rebase vs merge and of branching. I'm still shaky about undoing things, and the feature-branch idea from the end of the Remote tab session hasn't clicked yet.

When told to commit something myself I go blank on the details; using the 7-step framework with `git status` between steps:
1. Sync (`git switch main`; `git pull`)
2. Branch (`git switch -c <branch>`)
3. Work (create or edit files)
4. Save (`git add <file>`; `git commit -m "<message>"`)
5. Send (`git push -u origin <branch>`)
6. Merge (on GitHub: Compare & pull request → Create pull request → Merge pull request → Confirm merge → Delete branch)
7. Clean (`git switch main`; `git pull`; `git branch -d <branch>`)