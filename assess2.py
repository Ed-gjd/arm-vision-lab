"""Enter lerobot mode on follower (COM10), read both poses, compute startup jump."""
import time
from lerobot.motors.arm.arm import armMotorsBus, map_leader_to_follower

f = armMotorsBus(port="COM10", baudrate=1000000)   # follower
l = armMotorsBus(port="COM11", baudrate=1000000)   # leader
f.connect(); l.connect()
time.sleep(0.1)
f.enter_lerobot_mode()
time.sleep(0.3)
try:
    fp = f.read_positions()
except Exception as e:
    fp = None
    print("follower read failed:", repr(e))
try:
    lp = l.read_positions()
except Exception as e:
    lp = None
    print("leader read failed:", repr(e))
print("follower:", fp)
print("leader  :", lp)
if fp and lp:
    tgt = map_leader_to_follower(lp)
    print("mapped target:", tgt)
    print("diff:", [t - x for t, x in zip(tgt, fp)])
f.disconnect(); l.disconnect()
