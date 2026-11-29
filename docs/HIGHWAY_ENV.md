A collection of environments for autonomous driving and tactical decision-making tasks.  
Highway  
HighwayEnv is a collection of Gymnasium environments for decision-making in autonomous driving. It features various driving scenarios such as highway cruising, merging, intersection crossing, parking, car racing, and more — all with configurable observations, actions, dynamics, and rewards:

import gymnasium as gym  
import highway\_env

gym.register\_envs(highway\_env)

\# Initialise the environment  
env \= gym.make("highway-v0", config={"lanes\_count": 3}, render\_mode="human")

\# Reset the environment to generate the first observation  
obs, info \= env.reset()  
for \_ in range(1000):  
    \# this is where you would insert your policy  
    action \= env.action\_space.sample()

    \# step (transition) through the environment with the action  
    \# receiving the next observation, reward and if the episode has terminated or truncated  
    obs, reward, terminated, truncated, info \= env.step(action)

    \# If the episode has ended then we can reset to start a new episode  
    if terminated or truncated:  
        obs, info \= env.reset()

env.close()  
This documentation provides:

a quick start guide describing the environments and how to get started;

a description of the available environments and their configuration options;

a detailed guide covering the nuts and bolts of the project, and how you can contribute.

How to cite this work?  
If you use this package, please consider citing it with this piece of BibTeX:

@misc{highway-env,  
  author \= {Leurent, Edouard},  
  title \= {An Environment for Autonomous Driving Decision-Making},  
  year \= {2018},  
  publisher \= {GitHub},  
  journal \= {GitHub repository},  
  howpublished \= {\\url{https\://github.com/Farama-Foundation/HighwayEnv}},  
}

Installation  
To install the latest stable version, simply install with pip:

pip install highway-env  
or with uv:

uv pip install highway-env  
Special cases  
Ubuntu  
If you are on Linux, you may need additional dependencies for pygame-ce, which provides the graphics:

sudo apt-get update \-y  
sudo apt-get install \-y python-dev libsdl-image1.2-dev libsdl-mixer1.2-dev \\  
    libsdl-ttf2.0-dev libsdl1.2-dev libsmpeg-dev python-numpy subversion libportmidi-dev \\  
    ffmpeg libswscale-dev libavformat-dev libavcodec-dev libfreetype6-dev gcc  
Development version  
If you want to install the current development version (unstable\!):

pip install git+https\://github.com/Farama-Foundation/HighwayEnv  
or with uv:

uv pip install git+[https\://github.com/Farama-Foundation/HighwayEnv](https://github.com/Farama-Foundation/HighwayEnv)

Getting Started  
Making an environment  
Here is a quick example of how to create an environment:

import gymnasium  
import highway\_env  
from matplotlib import pyplot as plt  
%matplotlib inline

env \= gymnasium.make('highway-v0', render\_mode='rgb\_array')  
env.reset()  
for \_ in range(3):  
    action \= env.unwrapped.action\_type.actions\_indexes\["IDLE"\]  
    obs, reward, done, truncated, info \= env.step(action)  
    env.render()

plt.imshow(env.render())  
plt.show()  
../\_images/quickstart\_0\_0.png  
All the environments  
Here is the list of all the environments available and their descriptions:

Highway

Merge

Roundabout

Parking

Intersection

Racetrack

Configuring an environment  
The observations, actions, dynamics and rewards of an environment are parametrized by a configuration, defined as a config dictionary.

For example, the number of lanes can be changed with:

env \= gymnasium.make(  
  "highway-v0",  
  config={"lanes\_count": 2},  
  render\_mode='rgb\_array',  
)  
env.reset()  
plt.imshow(env.render())  
plt.show()  
../\_images/quickstart\_1\_0.png  
After environment creation, the configuration can be accessed using the config attribute.

import pprint

pprint.pprint(env.unwrapped.config)  
{'action': {'type': 'DiscreteMetaAction'},  
 'centering\_position': \[0.3, 0.5\],  
 'collision\_reward': \-1,  
 'controlled\_vehicles': 1,  
 'duration': 40,  
 'ego\_spacing': 2,  
 'high\_speed\_reward': 0.4,  
 'initial\_lane\_id': None,  
 'lane\_change\_reward': 0,  
 'lanes\_count': 2,  
 'manual\_control': False,  
 'neighbour\_vehicles\_connected\_lanes': False,  
 'normalize\_reward': True,  
 'observation': {'type': 'Kinematics'},  
 'offroad\_terminal': False,  
 'offscreen\_rendering': True,  
 'other\_vehicles\_type': 'highway\_env.vehicle.behavior.IDMVehicle',  
 'policy\_frequency': 1,  
 'real\_time\_rendering': False,  
 'render\_agent': True,  
 'reward\_speed\_range': \[20, 30\],  
 'right\_lane\_reward': 0.1,  
 'scaling': 5.5,  
 'screen\_height': 150,  
 'screen\_width': 600,  
 'show\_trajectories': False,  
 'simulation\_frequency': 15,  
 'vehicles\_count': 50,  
 'vehicles\_density': 1}  
Training an agent  
Reinforcement Learning agents can be trained using libraries such as eleurent/rl-agents, openai/baselines or Stable Baselines3.

Here is an example of SB3’s DQN implementation trained on highway-fast-v0 with its default kinematics observation and an MLP model.

Colab

import gymnasium  
import highway\_env  
from stable\_baselines3 import DQN

env \= gymnasium.make("highway-fast-v0")  
model \= DQN('MlpPolicy', env,  
              policy\_kwargs=dict(net\_arch=\[256, 256\]),  
              learning\_rate=5e-4,  
              buffer\_size=15000,  
              learning\_starts=200,  
              batch\_size=32,  
              gamma=0.8,  
              train\_freq=1,  
              gradient\_steps=1,  
              target\_update\_interval=50,  
              verbose=1,  
              tensorboard\_log="highway\_dqn/")  
model.learn(int(2e4))  
model.save("highway\_dqn/model")

\# Load and test saved model  
model \= DQN.load("highway\_dqn/model")  
while True:  
  done \= truncated \= False  
  obs, info \= env.reset()  
  while not (done or truncated):  
    action, \_states \= model.predict(obs, deterministic=True)  
    obs, reward, done, truncated, info \= env.step(action)  
    env.render()  
A full run takes about 25mn on my laptop (fps=14). The following results are obtained:

../\_images/highway\_fast\_dqn.png  
Training curves, for 5 random seeds.

../\_images/highway\_fast\_dqn.gif  
Video of an episode run with the trained policy.

Note

There are several ways to get better performances. For instance, SB3 provides only vanilla Deep Q-Learning and has no extensions such as Double-DQN, Dueling-DQN and Prioritized Experience Replay. However, eleurent/rl-agents’s implementation of DQN does provide those extensions, which yields better results. Improvements can also be obtained by changing the observation type or the model, see the FAQ.

Examples on Google Colab  
Several scripts and notebooks to train driving policies on HighwayEnv are available on this page. Here are a few of them:

Highway with image observations and a CNN model Colab Train SB3’s DQN on highway-fast-v0 , but using image observations and a CNN model for the value function.

Trajectory Planning on Highway Colab Plan a trajectory on highway-v0 using the OPD \[HM08\] implementation from eleurent/rl-agents.

A Model-based Reinforcement Learning tutorial on Parking Colab A tutorial written for RLSS 2019 and demonstrating the principle of model-based reinforcement learning on the parking-v0 task.

Parking with Hindsight Experience Replay Colab Train a goal-conditioned parking-v0 policy using the HER \[AWR+17\] implementation from stable-baselines.

Intersection with DQN and social attention Colab Train an intersection-v0 crossing policy using the social attention architecture \[LM19\] and the DQN implementation from eleurent/rl-agents.

Environments  
HighwayEnv includes the following ten environments for autonomous driving decision-making. Each environment features configurable observations, actions, dynamics, and rewards — see Configuring an environment for details.

Environment

Description

Action type

Highway

Drive fast on a multilane highway while avoiding collisions.

Discrete

Merge

Merge onto a highway from an on-ramp through dense traffic.

Discrete

Roundabout

Navigate a roundabout with merging and exiting traffic.

Discrete

Parking

Park in a given space with the correct heading (goal-conditioned).

Continuous

Intersection

Cross an unsignalized intersection among other vehicles.

Discrete

Racetrack

Follow a racetrack as fast as possible while staying on the road.

Continuous

Lane Keeping

Steer to follow a sine-wave lane using bicycle dynamics.

Continuous

Two Way

Overtake on a two-way road with oncoming traffic (risk management).

Discrete

Exit

Navigate across lanes to reach a highway exit ramp.

Discrete

U-Turn

Overtake blocking vehicles through a double-lane U-turn.

Discrete

All environments follow the Gymnasium API and are highly configurable via arguments specified in each environment’s documentation.

Highway  
In this task, the ego-vehicle is driving on a multilane highway populated with other vehicles. The agent’s objective is to reach a high speed while avoiding collisions with neighbouring vehicles. Driving on the right side of the road is also rewarded.

../../\_images/highway.gif  
Usage  
env \= gym.make("highway-v0")  
Default configuration  
{  
    "observation": {  
        "type": "Kinematics"  
    },  
    "action": {  
        "type": "DiscreteMetaAction",  
    },  
    "lanes\_count": 4,  
    "vehicles\_count": 50,  
    "controlled\_vehicles": 1,  
    "initial\_lane\_id": None,  
    "duration": 40,  \# \[s\]  
    "ego\_spacing": 2,  
    "vehicles\_density": 1,  
    "collision\_reward": \-1,  \# The reward received when colliding with a vehicle.  
    "right\_lane\_reward": 0.1,  \# The reward received when driving on the right-most lanes, linearly mapped to zero for other lanes.  
    "high\_speed\_reward": 0.4,  \# The reward received when driving at full speed, linearly mapped to zero for lower speeds according to config\["reward\_speed\_range"\].  
    "lane\_change\_reward": 0,  \# The reward received at each lane change action.  
    "reward\_speed\_range": \[20, 30\],  \# \[m/s\] The reward for high speed is mapped linearly from this range to \[0, 1\].  
    "normalize\_reward": True,  
    "offroad\_terminal": False,  
    "simulation\_frequency": 15,  \# \[Hz\]  
    "policy\_frequency": 1,  \# \[Hz\]  
    "other\_vehicles\_type": "highway\_env.vehicle.behavior.IDMVehicle",  
    "screen\_width": 600,  \# \[px\]  
    "screen\_height": 150,  \# \[px\]  
    "centering\_position": \[0.3, 0.5\],  
    "scaling": 5.5,  
    "show\_trajectories": False,  
    "render\_agent": True,  
    "offscreen\_rendering": None  
}  
More specifically, it is defined in:

classmethod HighwayEnv.default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

Faster variant  
A faster (x15 speedup) variant is also available with:

env \= gym.make("highway-fast-v0")  
The details of this variant are described here.

API  
class highway\_env.envs.highway\_env.HighwayEnv(config: dict \= None, render\_mode: str \| None \= None)\[source\]  
A highway driving environment.

The vehicle is driving on a straight highway with several lanes, and is rewarded for reaching a high speed, staying on the rightmost lanes and avoiding collisions.

classmethod default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

Merge  
In this task, the ego-vehicle starts on a main highway but soon approaches a road junction with incoming vehicles on the access ramp. The agent’s objective is now to maintain a high speed while making room for the vehicles so that they can safely merge in the traffic.

../../\_images/merge-env.gif  
Usage  
env \= gym.make("merge-v0")  
Versions  
ID

Description

merge-v0

Initial version. Same-segment neighbour search only (neighbour\_vehicles\_connected\_lanes=False). Preserved for reproducibility.

merge-v1

Connected-lane neighbour search enabled by default. Recommended for new experiments.

merge-generic-v0

Generic configurable merge map. Same-segment neighbour search only.

merge-generic-v1

Generic merge map with connected-lane neighbour search enabled.

See Neighbour vehicles for details.

Default configuration  
{  
    "observation": {  
        "type": "Kinematics"  
    },  
    "action": {  
        "type": "DiscreteMetaAction"  
    },  
    "collision\_reward": \-1,  
    "right\_lane\_reward": 0.1,  
    "high\_speed\_reward": 0.2,  
    "reward\_speed\_range": \[20, 30\],  
    "merging\_speed\_reward": \-0.5,  
    "lane\_change\_reward": \-0.05,  
    "simulation\_frequency": 15,  \# \[Hz\]  
    "policy\_frequency": 1,  \# \[Hz\]  
    "other\_vehicles\_type": "highway\_env.vehicle.behavior.IDMVehicle",  
    "screen\_width": 600,  \# \[px\]  
    "screen\_height": 150,  \# \[px\]  
    "centering\_position": \[0.3, 0.5\],  
    "scaling": 5.5,  
    "show\_trajectories": False,  
    "render\_agent": True,  
    "offscreen\_rendering": None  
}  
More specifically, it is defined in:

classmethod MergeEnv.default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

API  
class highway\_env.envs.merge\_env.MergeEnv(config: dict \= None, render\_mode: str \| None \= None)\[source\]  
A highway merge negotiation environment.

The ego-vehicle is driving on a highway and approached a merge, with some vehicles incoming on the access ramp. It is rewarded for maintaining a high speed and avoiding collisions, but also making room for merging vehicles.

classmethod default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

Roundabout  
In this task, the ego-vehicle is approaching a roundabout with flowing traffic. It will follow its planned route automatically, but has to handle lane changes and longitudinal control to pass the roundabout as fast as possible while avoiding collisions.

../../\_images/roundabout-env.gif  
Usage  
env \= gym.make("roundabout-v0")  
Versions  
ID

Description

roundabout-v0

Initial version. Same-segment neighbour search only. Preserved for reproducibility.

roundabout-v1

Connected-lane neighbour search enabled by default. Recommended for new experiments.

roundabout-generic-v0

Initial generic roundabout map. Same-segment neighbour search only.

roundabout-generic-v1

Generic roundabout map with connected-lane neighbour search enabled.

See Neighbour vehicles for details.

Default configuration  
{  
    "observation": {  
        "type": "Kinematics",  
        "absolute": True,  
        "features\_range": {  
            "x": \[-100, 100\],  
            "y": \[-100, 100\],  
            "vx": \[-15, 15\],  
            "vy": \[-15, 15\],  
        },  
    },  
    "action": {  
        "type": "DiscreteMetaAction",  
        "target\_speeds": \[0, 8, 16\],  
    },  
    "incoming\_vehicle\_destination": None,  
    "collision\_reward": \-1,  
    "high\_speed\_reward": 0.2,  
    "right\_lane\_reward": 0,  
    "lane\_change\_reward": \-0.05,  
    "normalize\_reward": True,  
    "duration": 11,  \# \[s\]  
    "simulation\_frequency": 15,  \# \[Hz\]  
    "policy\_frequency": 1,  \# \[Hz\]  
    "other\_vehicles\_type": "highway\_env.vehicle.behavior.IDMVehicle",  
    "screen\_width": 600,  \# \[px\]  
    "screen\_height": 600,  \# \[px\]  
    "centering\_position": \[0.5, 0.6\],  
    "scaling": 5.5,  
    "show\_trajectories": False,  
    "render\_agent": True,  
    "offscreen\_rendering": None  
}  
More specifically, it is defined in:

classmethod RoundaboutEnv.default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

API  
class highway\_env.envs.roundabout\_env.RoundaboutEnv(config: dict \= None, render\_mode: str \| None \= None)\[source\]  
classmethod default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

Parking  
A goal-conditioned continuous control task in which the ego-vehicle must park in a given space with the appropriate heading.

../../\_images/parking-env.gif  
Usage  
env \= gym.make("parking-v0")  
Versions  
ID

Description

parking-v0

Default parking task with an empty lot.

parking-ActionRepeat-v0

Lower policy frequency (1 Hz) and shorter episode (20 s).

parking-parked-v0

Lot populated with 10 parked vehicles as obstacles.

Default configuration  
{  
    "observation": {  
        "type": "KinematicsGoal",  
        "features": \['x', 'y', 'vx', 'vy', 'cos\_h', 'sin\_h'\],  
        "scales": \[100, 100, 5, 5, 1, 1\],  
        "normalize": False  
    },  
    "action": {  
        "type": "ContinuousAction"  
    },  
    "reward\_weights": \[1, 0.3, 0, 0, 0.02, 0.02\],  
    "success\_goal\_reward": 0.12,  
    "collision\_reward": \-5,  
    "steering\_range": np.deg2rad(45),  
    "simulation\_frequency": 15,  
    "policy\_frequency": 5,  
    "duration": 100,  
    "controlled\_vehicles": 1,  
    "vehicles\_count": 0,  
    "add\_walls": True,  
    "screen\_width": 600,  
    "screen\_height": 300,  
    "centering\_position": \[0.5, 0.5\],  
    "scaling": 7,  
    "show\_trajectories": False,  
    "render\_agent": True,  
    "offscreen\_rendering": None  
}  
More specifically, it is defined in:

classmethod ParkingEnv.default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

API  
class highway\_env.envs.parking\_env.ParkingEnv(config: dict \= None, render\_mode: str \| None \= None)\[source\]  
A continuous control environment.

It implements a reach-type task, where the agent observes their position and speed and must control their acceleration and steering so as to reach a given goal.

Credits to Munir Jojo-Verge for the idea and initial implementation.

classmethod default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

define\_spaces() → None\[source\]  
Set the types and spaces of observation and action from config.

compute\_reward(achieved\_goal: ndarray, desired\_goal: ndarray, info: dict, p: float \= 0.5) → float\[source\]  
Proximity to the goal is rewarded

We use a weighted p-norm

Parameters:  
achieved\_goal – the goal that was achieved

desired\_goal – the goal that was desired

info (dict) – any supplementary information

p – the Lp^p norm used in the reward. Use p\<1 to have high kurtosis for rewards in \[0, 1\]

Returns:  
the corresponding reward

Intersection  
An intersection negotiation task with dense traffic.

../../\_images/intersection-env.gif  
Warning

It’s quite hard to come up with good decentralized behaviors for other agents to avoid each other. Of course, this could be achieved by sophisticated centralized schedulers, or traffic lights, but to keep things simple a rudimentary collision prediction was added in the behaviour of other vehicles.

This simple system sometime fails which results in collisions, blocking the way for the ego-vehicle. I figured it was fine for my own purpose, since it did not happen too often and it’s reasonable to expect the ego-vehicle to simply wait the end of episode in these situations. But I agree that it is not ideal, and I welcome any contribution on that matter.

Update (v1.12): this is due to an oversight in neighbour vehicle detection, check Neighbour vehicles for explanation. Many thanks to @m-walters for reporting this bug and @Lidang-Jiang for proposing a fix.

Usage  
env \= gym.make("intersection-v0")  
Versions  
ID

Description

intersection-v0

Initial version. Same-segment neighbour search only. Preserved for reproducibility.

intersection-v1

Continuous-action variant. Same neighbour search as intersection-v0.

intersection-v2

Connected-lane neighbour search enabled by default. Recommended for new experiments.

intersection-multi-agent-v0

Multi-agent initial version. Same-segment neighbour search only.

intersection-multi-agent-v1

Multi-agent variant with MultiAgentWrapper. Same neighbour search as v0.

intersection-multi-agent-v2

Multi-agent variant with connected-lane neighbour search enabled.

See Neighbour vehicles for details.

Default configuration  
{  
    "observation": {  
        "type": "Kinematics",  
        "vehicles\_count": 15,  
        "features": \["presence", "x", "y", "vx", "vy", "cos\_h", "sin\_h"\],  
        "features\_range": {  
            "x": \[-100, 100\],  
            "y": \[-100, 100\],  
            "vx": \[-20, 20\],  
            "vy": \[-20, 20\],  
        },  
        "absolute": True,  
        "flatten": False,  
        "observe\_intentions": False  
    },  
    "action": {  
        "type": "DiscreteMetaAction",  
        "longitudinal": True,  
        "lateral": False,  
        "target\_speeds": \[0, 4.5, 9\],  
    },  
    "duration": 13,  \# \[s\]  
    "destination": "o1",  
    "controlled\_vehicles": 1,  
    "initial\_vehicle\_count": 10,  
    "spawn\_probability": 0.6,  
    "screen\_width": 600,  
    "screen\_height": 600,  
    "centering\_position": \[0.5, 0.6\],  
    "scaling": 5.5 \* 1.3,  
    "collision\_reward": \-5,  
    "high\_speed\_reward": 1,  
    "arrived\_reward": 1,  
    "reward\_speed\_range": \[7.0, 9.0\],  
    "normalize\_reward": False,  
    "offroad\_terminal": False,  
}  
More specifically, it is defined in:

classmethod IntersectionEnv.default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

API  
class highway\_env.envs.intersection\_env.IntersectionEnv(config: dict \= None, render\_mode: str \| None \= None)\[source\]  
classmethod default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

step(action: int) → tuple\[ndarray, float, bool, bool, dict\]\[source\]  
Perform an action and step the environment dynamics.

The action is executed by the ego-vehicle, and all other vehicles on the road performs their default behaviour for several simulation timesteps until the next decision making step.

Parameters:  
action – the action performed by the ego-vehicle

Returns:  
a tuple (observation, reward, terminated, truncated, info)

Racetrack  
A continuous control environment, where the agent has to follow the tracks while avoiding collisions with other vehicles.

Credits and many thanks to @supperted825 for the idea and initial implementation.

../../\_images/racetrack-env.gif  
Usage  
env \= gym.make("racetrack-v0")  
Versions  
ID

Description

racetrack-v0

Initial version. Same-segment neighbour search only. Preserved for reproducibility.

racetrack-v1

Connected-lane neighbour search enabled by default. Recommended for new experiments.

racetrack-large-v0

Large three-lane map. Same-segment neighbour search only.

racetrack-large-v1

Large map with connected-lane neighbour search enabled.

racetrack-oval-v0

Oval map. Same-segment neighbour search only.

racetrack-oval-v1

Oval map with connected-lane neighbour search enabled.

See Neighbour vehicles for details.

Default configuration  
{  
    "observation": {  
        "type": "OccupancyGrid",  
        "features": \['presence', 'on\_road'\],  
        "grid\_size": \[\[-18, 18\], \[-18, 18\]\],  
        "grid\_step": \[3, 3\],  
        "as\_image": False,  
        "align\_to\_vehicle\_axes": True  
    },  
    "action": {  
        "type": "ContinuousAction",  
        "longitudinal": False,  
        "lateral": True,  
        "target\_speeds": \[0, 5, 10\],  
    },  
    "simulation\_frequency": 15,  
    "policy\_frequency": 5,  
    "duration": 300,  
    "collision\_reward": \-1,  
    "lane\_centering\_cost": 4,  
    "lane\_centering\_reward": 1,  
    "action\_reward": \-0.3,  
    "controlled\_vehicles": 1,  
    "other\_vehicles": 1,  
    "speed\_limit": 10.0,  
    "terminate\_off\_road": True,  
    "screen\_width": 600,  
    "screen\_height": 600,  
    "centering\_position": \[0.5, 0.5\],  
    "show\_trajectories": False,  
    "render\_agent": True,  
    "offscreen\_rendering": None  
}  
More specifically, it is defined in:

classmethod RacetrackEnv.default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

API  
class highway\_env.envs.racetrack\_env.RacetrackEnv(config: dict \= None, render\_mode: str \| None \= None)\[source\]  
A continuous control environment.

The agent needs to learn two skills: \- follow the tracks \- avoid collisions with other vehicles

Credits and many thanks to @supperted825 for the idea and initial implementation. See https\://github.com/Farama-Foundation/HighwayEnv/issues/231

classmethod default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

Lane Keeping  
A pure lateral control task using a bicycle dynamics model. The agent must steer to follow a sine-wave lane with no other traffic. The reward is maximised when the vehicle stays centred on the lane.

../../\_images/lane-keeping-env.gif  
Usage  
env \= gym.make("lane-keeping-v0")  
Default configuration  
{  
    "observation": {  
        "type": "AttributesObservation",  
        "attributes": \["state", "derivative", "reference\_state"\],  
    },  
    "action": {  
        "type": "ContinuousAction",  
        "steering\_range": \[-np.pi / 3, np.pi / 3\],  
        "longitudinal": False,  
        "lateral": True,  
        "dynamical": True,  
    },  
    "simulation\_frequency": 10,  
    "policy\_frequency": 10,  
    "state\_noise": 0.05,  
    "derivative\_noise": 0.05,  
    "screen\_width": 600,  
    "screen\_height": 250,  
    "scaling": 7,  
    "centering\_position": \[0.4, 0.5\],  
}  
More specifically, it is defined in:

classmethod LaneKeepingEnv.default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

API  
class highway\_env.envs.lane\_keeping\_env.LaneKeepingEnv(config: dict \= None)\[source\]  
A lane keeping control task.

classmethod default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

step(action: ndarray) → tuple\[ndarray, float, bool, bool, dict\]\[source\]  
Perform an action and step the environment dynamics.

The action is executed by the ego-vehicle, and all other vehicles on the road performs their default behaviour for several simulation timesteps until the next decision making step.

Parameters:  
action – the action performed by the ego-vehicle

Returns:  
a tuple (observation, reward, terminated, truncated, info)

Two Way  
A risk management task: the agent is driving on a two-way road with oncoming traffic. It must balance making progress by overtaking slower vehicles and ensuring safety. These conflicting objectives are implemented by a reward signal and a constraint signal, in the CMDP/BMDP framework.

../../\_images/two-way-env.gif  
Usage  
env \= gym.make("two-way-v0")  
Default configuration  
{  
    "observation": {  
        "type": "TimeToCollision",  
        "horizon": 5,  
    },  
    "action": {  
        "type": "DiscreteMetaAction",  
    },  
    "collision\_reward": 0,  
    "left\_lane\_constraint": 1,  
    "left\_lane\_reward": 0.2,  
    "high\_speed\_reward": 0.8,  
}  
More specifically, it is defined in:

classmethod TwoWayEnv.default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

API  
class highway\_env.envs.two\_way\_env.TwoWayEnv(config: dict \= None, render\_mode: str \| None \= None)\[source\]  
A risk management task: the agent is driving on a two-way lane with icoming traffic.

It must balance making progress by overtaking and ensuring safety.

These conflicting objectives are implemented by a reward signal and a constraint signal, in the CMDP/BMDP framework.

classmethod default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

Exit  
In this task, the ego-vehicle is driving on a multilane highway and must navigate across lanes to reach an exit ramp. The agent’s objective is to successfully take the exit while maintaining speed and avoiding collisions with surrounding traffic.

../../\_images/exit-env.gif  
Usage  
env \= gym.make("exit-v0")  
Versions  
ID

Description

exit-v0

Initial version. Same-segment neighbour search only. Preserved for reproducibility.

exit-v1

Connected-lane neighbour search enabled by default. Recommended for new experiments.

See Neighbour vehicles for details.

Default configuration  
{  
    "observation": {  
        "type": "ExitObservation",  
        "vehicles\_count": 15,  
        "features": \["presence", "x", "y", "vx", "vy", "cos\_h", "sin\_h"\],  
        "clip": False,  
    },  
    "action": {  
        "type": "DiscreteMetaAction",  
        "target\_speeds": \[18, 24, 30\],  
    },  
    "lanes\_count": 6,  
    "collision\_reward": 0,  
    "high\_speed\_reward": 0.1,  
    "right\_lane\_reward": 0,  
    "normalize\_reward": True,  
    "goal\_reward": 1,  
    "vehicles\_count": 20,  
    "vehicles\_density": 1.5,  
    "controlled\_vehicles": 1,  
    "duration": 18,  \# \[s\]  
    "simulation\_frequency": 5,  
    "scaling": 5,  
}  
More specifically, it is defined in:

classmethod ExitEnv.default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

API  
class highway\_env.envs.exit\_env.ExitEnv(config: dict \= None, render\_mode: str \| None \= None)\[source\]  
classmethod default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

step(action) → tuple\[ndarray, float, bool, bool, dict\]\[source\]  
Perform an action and step the environment dynamics.

The action is executed by the ego-vehicle, and all other vehicles on the road performs their default behaviour for several simulation timesteps until the next decision making step.

Parameters:  
action – the action performed by the ego-vehicle

Returns:  
a tuple (observation, reward, terminated, truncated, info)

U-Turn  
A U-turn risk analysis task: the agent overtakes vehicles that are blocking the traffic while navigating a double-lane U-turn. Six strategically placed vehicles force the agent to balance high-speed overtaking with ensuring safety.

../../\_images/u-turn-env.gif  
Usage  
env \= gym.make("u-turn-v0")  
Versions  
ID

Description

u-turn-v0

Initial version. Same-segment neighbour search only. Preserved for reproducibility.

u-turn-v1

Connected-lane neighbour search enabled by default. Recommended for new experiments.

See Neighbour vehicles for details.

Default configuration  
{  
    "observation": {  
        "type": "TimeToCollision",  
        "horizon": 16,  
    },  
    "action": {  
        "type": "DiscreteMetaAction",  
        "target\_speeds": \[8, 16, 24\],  
    },  
    "screen\_width": 789,  
    "screen\_height": 289,  
    "duration": 10,  \# \[s\]  
    "collision\_reward": \-1.0,  
    "left\_lane\_reward": 0.1,  
    "high\_speed\_reward": 0.4,  
    "reward\_speed\_range": \[8, 24\],  
    "normalize\_reward": True,  
    "offroad\_terminal": False,  
}  
More specifically, it is defined in:

classmethod UTurnEnv.default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

API  
class highway\_env.envs.u\_turn\_env.UTurnEnv(config: dict \= None, render\_mode: str \| None \= None)\[source\]  
U-Turn risk analysis task: the agent overtakes vehicles that are blocking the traffic. High speed overtaking must be balanced with ensuring safety.

classmethod default\_config() → dict\[source\]  
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

