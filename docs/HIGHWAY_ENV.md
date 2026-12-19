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

Random Road
Agent has low-level controls of a car and needs to navigate a procedurally generated road network to a goal (parking spot).

The rules are minimal:

Get to your destination in as little time as possible

Don’t crash

../../_images/random-road.gif
Usage
Install the optional dependency before using procedural road generation:

pip install "highway-env[random-road]"
env = gym.make("random-road-v0")
env.reset()
Custom generation parameters are passed via config. A deterministic seed can also be specified with env.reset:

generation_params =  {
    "target_num_endpoints": 50,
    "forward_speed": 10,
    "age_of_maturity": 4,
    "lane_width": 15,
    "perlin_variation_params": {
        "jitteriness": {"upper": 0.1, "lower": 0.0},
        "max_turn_speed": {"upper": 4.0, "lower": 0.01},
        "replication_chance": {"upper": 0.7, "lower": 0.0},
        "spontaneous_death_chance": {"upper": 0.0, "lower": 0.0},
    },
    "disable_prints": False,
}
env = gym.make("random-road-v0")
config = {"generation_params": generation_params}
env.reset(seed = 0, options = {'config': config})
Note

It is recommended to pass the generation parameters via options['config'] on calling reset and not at initialization. This is because, during initialization, env.reset is internally called and generates a road network (before being undone by the first external env.reset call). If you decide to provide your own generation parameters under config in gym.make, the vestigal generation call will take an unnecessarily longer amount of time compared to the automatically provided default parameters, which has a target_num_endpoints of only 5 and should finish instantly without significant overhead.

Additionally, pre-existing lanes may be saved for reuse to prevent the unnecessary overhead of generating the same road network from scratch every round. To do this, use config['preloaded_lanes'] This will overrule your choice of seed and generation parameters.

from highway_env.road.generation.generator import {
    save_lanes_to_disk,
    load_lanes_from_disk,
}

env = gym.make("random-road-v0")
env.reset()
save_lanes_to_disk("lanes.npz", env.unwrapped.lanes)

[...]

preloaded_lanes = load_lanes_from_disk("lanes.npz")
config = {"preloaded_lanes": preloaded_lanes}
env.reset(options = {'config': config})
Versions
ID

Description

random-road-v0

Initial version. Single-agent only.

Default configuration
{
    "observation": {
        "type": "DictObservation",
        "observation_configs": {
            "lane_lidar": {"type": "LaneLidarObservation"},
            "navigation": {"type": "NavigationObservation"},
            "relative_goal": {"type": "RelativeGoalObservation"},
            "lidar": {"type": "LidarObservation"},
        },
    },
    "action": {"type": "ContinuousAction"},
    "screen_width": 1200,
    "screen_height": 700,
    "max_timesteps": 1000,
    "curb_collision_reward": -10,
    "car_collision_reward": -20,
    "parking_reward": 10,
    "parking_score_threshold": 0.7,
    "parking_score_weights": [0.5, 1, 3],
    "route_following_reward_scalar": 0.1,
    "timestep_reward": -0.01,
    "parking_seed": 0,
    "generation_params": None,
    "preloaded_lanes": None,
    "lane_partition_gridsize": 30,
}
More specifically, it is defined in:

classmethod RandomRoadEnv.default_config() → dict[source]
max_timesteps: number of policy timesteps before truncation

curb_collision_reward: one-time penalty after hitting lane border

car_collision_reward: one-time penalty after hitting another vehicle or object

parking_reward: one-time reward after parking in the goal parking spot

parking_score_threshold: determines the threshold of proximity to be parked

parking_score_weights: specifies how much position, velocity, and alignment matter

route_following_reward_scalar: determines the reward/penalty gained by traveling towards/away from the next waypoint

timestep_reward: step/living penalty

parking_seed: pseudorandom seed for determining the placement of parking spots within a generated road network

generation_params: custom parameters to be passed for generation

preloaded_lanes: prevents generation of a new road network by providing an already existing one

lane_partition_gridsize: the size of the grids when partitioning lanes for proximal checks. A lower value can reduce the number of unnecessary checks in dense networks.

Rewards
Curb collision penalty

Vehicle-Vehicle collision penalty

Parking reward

Timestep punishment (incentivizes speed)

Route-following reward (scalar projection of velocity onto navigation arrow)

Termination & Truncation
Termination occurs when an agent either crashes or parks successfully. Truncation will occur after a fixed number of timesteps.

API
class highway_env.envs.random_road_env.RandomRoadEnv(config: dict | None = None, render_mode: str | None = None)[source]
A navigation, negotiation, and parking environment set on a procedurally generated road network.

The goal of an agent is to get to a parking spot as soon as possible without crashing into a curb or other vehicle.

classmethod default_config() → dict[source]
max_timesteps: number of policy timesteps before truncation

curb_collision_reward: one-time penalty after hitting lane border

car_collision_reward: one-time penalty after hitting another vehicle or object

parking_reward: one-time reward after parking in the goal parking spot

parking_score_threshold: determines the threshold of proximity to be parked

parking_score_weights: specifies how much position, velocity, and alignment matter

route_following_reward_scalar: determines the reward/penalty gained by traveling towards/away from the next waypoint

timestep_reward: step/living penalty

parking_seed: pseudorandom seed for determining the placement of parking spots within a generated road network

generation_params: custom parameters to be passed for generation

preloaded_lanes: prevents generation of a new road network by providing an already existing one

lane_partition_gridsize: the size of the grids when partitioning lanes for proximal checks. A lower value can reduce the number of unnecessary checks in dense networks.

define_spaces() → None[source]
Set the types and spaces of observation and action from config.

create_parking_spots(num_spots: int, spot_width: float, spot_height: float, rng: Generator) → bool[source]
Parameters:
num_spots – number of parking spots to generate

spot_width – width of parking spot [must be less than the lane_width]

spot_height – length of parking spot [must be less than forward_speed]

rng – random number generator

Returns:
whether or not there was enough space to generate the specified number of spots

Make your own environment
Here are the steps required to create a new environment.

Note

Pull requests are welcome!

Set up files
See How do I set up a development environment with pinned dependency versions? for instructions on setting up a development environment with pinned dependency versions.

Create a new your_env.py file in highway_env/envs/

Define a class YourEnv, that must inherit from AbstractEnv

This class provides several useful functions:

A default_config() method, that provides a default configuration dictionary that can be overloaded.

A define_spaces() method, that gives access to a choice of observation and action types, set from the environment configuration

A step() method, which executes the desired actions (at policy frequency) and simulate the environment (at simulation frequency)

A render() method, which renders the environment.

Create the scene
The first step is to create a RoadNetwork that describes the geometry and topology of roads and lanes in the scene. This should be achieved in a YourEnv._make_road() method, called from YourEnv.reset() to set the self.road field.

See Roads for reference, and existing environments as examples.

Create the vehicles
The second step is to populate your road network with vehicles. This should be achieved in a YourEnv._make_road() method, called from YourEnv.reset() to set the self.road.vehicles list of Vehicle.

First, define the controlled ego-vehicle by setting self.vehicle. The class of controlled vehicle depends on the choice of action type, and can be accessed as self.action_type.vehicle_class. Other vehicles can be created more freely, and added to the self.road.vehicles list.

See vehicle behaviors for reference, and existing environments as examples.

Make the environment configurable
To make a part of your environment configurable, overload the default_config() method to define new {"config_key": value} pairs with default values. These configurations then be accessed in your environment implementation with self.unwrapped.config["config_key"], and once the environment is created, it can be configured with env.unwrapped.config["config_key"] = other_value followed by env.reset().

Register the environment
In highway_env/envs/__init__.py, add the following import:

from highway_env.envs.your_env import YourEnv
Then add "YourEnv" to the __all__ list.

After all that, in highway_env/__init__.py, add your env in the _register_highway_envs() function:

register(
    id="your-env-v0",
    entry_point="highway_env.envs:YourEnv"
)
Lastly, since we modified the source, reinstall highway-env so your new code gets picked up:

uv pip install .
Profit
That’s it! You should now be able to run the environment.

import gymnasium as gym
import highway_env

gym.register_envs(highway_env)  # this is a no-op to satisfy linters & IDE

env = gym.make("your-env-v0")
obs, info = env.reset()
obs, reward, terminated, truncated, info = env.step(env.action_space.sample())
env.render()
API
highway_env.__init__._register_highway_envs()[source]
Import the envs module so that envs register themselves.

This function is idempotent: calling it multiple times (e.g. when gymnasium resolves a "highway_env:env-id" spec in a subprocess) will not raise duplicate-registration errors.

class highway_env.envs.common.abstract.ConnectedLaneNeighboursMixin[source]
A mixin class introduced in v1.12 to enable new behaviour for neighbour vehicles detection.

See https://github.com/Farama-Foundation/HighwayEnv/pull/667

class highway_env.envs.common.abstract.AbstractEnv(config: dict | None = None, render_mode: str | None = None)[source]
A generic environment for various tasks involving a vehicle driving on a road.

The environment contains a road populated with vehicles, and a controlled ego-vehicle that can change lane and speed. The action space is fixed, but the observation space and reward function must be defined in the environment implementations.

PERCEPTION_DISTANCE = 200.0
The maximum distance of any vehicle present in the observation [m]

property vehicle: Vehicle
First (default) controlled vehicle.

classmethod default_config() → dict[source]
Default environment configuration.

Can be overloaded in environment implementations, or by calling configure(). :return: a configuration dict

define_spaces() → None[source]
Set the types and spaces of observation and action from config.

_reward(action: int | ndarray) → float[source]
Return the reward associated with performing a given action and ending up in the current state.

Parameters:
action – the last action performed

Returns:
the reward

_rewards(action: int | ndarray) → dict[str, float][source]
Returns a multi-objective vector of rewards.

If implemented, this reward vector should be aggregated into a scalar in _reward(). This vector value should only be returned inside the info dict.

Parameters:
action – the last action performed

Returns:
a dict of {‘reward_name’: reward_value}

_is_terminated() → bool[source]
Check whether the current state is a terminal state

:return:is the state terminal

_is_truncated() → bool[source]
Check we truncate the episode at the current step

Returns:
is the episode truncated

_info(obs: Observation, action: int | ndarray | None = None) → dict[source]
Return a dictionary of additional information

Parameters:
obs – current observation

action – current action

Returns:
info dict

reset(*, seed: int | None = None, options: dict | None = None) → tuple[Observation, dict][source]
Reset the environment to it’s initial configuration

Parameters:
seed – The seed that is used to initialize the environment’s PRNG

options – Allows the environment configuration to specified through options[“config”]

Returns:
the observation of the reset state

_reset() → None[source]
Reset the scene: roads and vehicles.

This method must be overloaded by the environments.

step(action: int | ndarray) → tuple[Observation, float, bool, bool, dict][source]
Perform an action and step the environment dynamics.

The action is executed by the ego-vehicle, and all other vehicles on the road performs their default behaviour for several simulation timesteps until the next decision making step.

Parameters:
action – the action performed by the ego-vehicle

Returns:
a tuple (observation, reward, terminated, truncated, info)

_simulate(action: int | ndarray | None = None) → None[source]
Perform several steps of simulation with constant action.

render() → ndarray | None[source]
Render the environment.

Create a viewer if none exists, and use it to render an image.

close() → None[source]
Close the environment.

Will close the environment viewer if it exists.

_automatic_rendering() → None[source]
Automatically render the intermediate frames while an action is still ongoing.

This allows to render the whole video and not only single steps corresponding to agent decision-making. If a RecordVideo wrapper has been set, use it to capture intermediate frames.

simplify() → AbstractEnv[source]
Return a simplified copy of the environment where distant vehicles have been removed from the road.

This is meant to lower the policy computational load while preserving the optimal actions set.

Returns:
a simplified environment state

change_vehicles(vehicle_class_path: str) → AbstractEnv[source]
Change the type of all vehicles on the road

Parameters:
vehicle_class_path – The path of the class of behavior for other vehicles Example: “highway_env.vehicle.behavior.IDMVehicle”

Returns:
a new environment with modified behavior model for other vehicles

class highway_env.envs.common.abstract.MultiAgentWrapper(env)[source]
Wraps an environment to allow a modular transformation of the step() and reset() methods.

Parameters:
env – The environment to wrap

step(action)[source]
Uses the step() of the env that can be overwritten to change the returned data.

Frequently Asked Questions
This is a list of Frequently Asked Questions about HighwayEnv. Feel free to suggest new entries!

When I try to make an environment, I get an error gymnasium.error.NameNotFound: Environment highway doesn't exist.
This is probably because you have not imported HighwayEnv yet. Importing HighwayEnv would automatically registers the environments.

import gymnasium as gym
import highway_env

gym.register_envs(highway_env)  # this is a no-op to satisfy linters & IDE
The last line has no effect, it’s simply telling your IDE and/or linter that highway_env is actually being used!

I try to train an agent using the Kinematics Observation and an MLP model, but the resulting policy is not optimal. Why?
I also tend to get reasonable but sub-optimal policies using this observation-model pair. In [LM19], we argued that a possible reason is that the MLP output depends on the order of vehicles in the observation. Indeed, if the agent revisits a given scene but observes vehicles described in a different order, it will see it as a novel state and will not be able to reuse past information. Thus, the agent struggles to make use of its observation.

This can be addressed in two ways:

Change the model, to use a permutation-invariant architecture which will not be sensitive to the vehicles order, such as e.g. [QSMG17] or [LM19].

This example is implemented here (DQN) or here (SB3’s PPO).

Change the observation. For example, the Grayscale Image does not depend on an ordering. In this case, a CNN model is more suitable than an MLP model.

This example is implemented here (SB3’s DQN).

How do I set up a development environment with pinned dependency versions?
We use uv to manage development dependencies. The repository includes a uv.lock lockfile that pins exact dependency versions known to work together.

To install uv (if you don’t have it already):

Install with standalone installer.

or

pip install uv
Then clone the repository and sync with frozen (lockfile-pinned) versions:

git clone https://github.com/Farama-Foundation/HighwayEnv
cd HighwayEnv
uv sync --frozen
This creates a virtual environment and installs the project with all its dependencies at the exact versions recorded in the lockfile. To also install test or docs dependencies:

uv sync --frozen --group test
uv sync --frozen --group docs
uv sync --frozen --group dev   # both test and docs
Then run commands through the managed environment with uv run:

uv run pytest
What are the unit test coverage requirements for contributions?
Our CI runs two coverage checks on pull requests and pushes to main and test/** branches:

Total coverage — the highway_env package must stay at ≥ 85% line coverage.

Diff coverage — lines you add or change in highway_env/ must be ≥ 80% covered by tests.

Diff coverage only applies to lines you add or modify in highway_env/; it does not require every legacy gap in the package to be filled in one PR. Total coverage guards the overall baseline.

Run the same checks locally before opening a PR:

just coverage                              # both checks (diff vs origin/main)
just coverage-total                        # ≥ 85% on highway_env
just coverage-diff                         # ≥ 80% on changed highway_env lines
just coverage-diff upstream                # diff vs upstream/main
just coverage-diff upstream my-feature     # diff vs upstream/my-feature
Pass remote and branch as positional arguments (just coverage-diff upstream my-feature). See CONTRIBUTING.md for the full contributor guide.

My videos are too fast / have a low framerate.
This is because in gymnasium, a single video frame is generated at each call of env.step(action). However, in HighwayEnv, the policy typically runs at a low-level frequency (e.g. 1 Hz) so that a long action (e.g. change lane) actually corresponds to several (typically, 15) simulation frames. In order to also render these intermediate simulation frames, the following should be done:

import gymnasium as gym

# Wrap the env by a RecordVideo wrapper
env = gym.make("highway-v0")
env = RecordVideo(env, video_folder="run",
              episode_trigger=lambda e: True)  # record all episodes

# Provide the video recorder to the wrapped environment
# so it can send it intermediate simulation frames.
env.unwrapped.set_record_video_wrapper(env)

# Record a video as usual
obs, info = env.reset()
done = truncated = False:
while not (done or truncated):
    action = env.action_space.sample()
    obs, reward, done, truncated, info = env.step(action)
    env.render()
env.close()

Observations
For all environments, several types of observations can be used. They are defined in the observation module. Each environment comes with a default observation, which can be changed or customised using environment configurations. For instance,

import gymnasium as gym
import highway_env

env = gym.make(
    'highway-v0',
    config={
        "observation": {
            "type": "OccupancyGrid",
            "vehicles_count": 15,
            "features": ["presence", "x", "y", "vx", "vy", "cos_h", "sin_h"],
            "features_range": {
                "x": [-100, 100],
                "y": [-100, 100],
                "vx": [-20, 20],
                "vy": [-20, 20]
            },
            "grid_size": [[-27.5, 27.5], [-27.5, 27.5]],
            "grid_step": [5, 5],
            "absolute": False
        }
    }
)
env.reset()
Note

The "type" field in the observation configuration takes values defined in observation_factory() (see source)

Kinematics
The KinematicObservation is a 
 array that describes a list of 
 nearby vehicles by a set of features of size 
, listed in the "features" configuration field. For instance:

Vehicle





ego-vehicle

5.0

4.0

15.0

0

vehicle 1

-10.0

4.0

12.0

0

vehicle 2

13.0

8.0

13.5

0

…

…

…

…

…

vehicle V

22.2

10.5

18.0

0.5

Note

The ego-vehicle is always described in the first row. The default is ‘presence’, ‘x’, ‘y’, ‘vx’, ‘vy’, five features.

If configured with normalize=True (default), the observation is normalized within a fixed range, which gives for the range [100, 100, 20, 20]:

Vehicle





ego-vehicle

0.05

0.04

0.75

0

vehicle 1

-0.1

0.04

0.6

0

vehicle 2

0.13

0.08

0.675

0

…

…

…

…

…

vehicle V

0.222

0.105

0.9

0.025

If configured with absolute=False, the coordinates are relative to the ego-vehicle, except for the ego-vehicle which stays absolute.

Vehicle





ego-vehicle

0.05

0.04

0.75

0

vehicle 1

-0.15

0

-0.15

0

vehicle 2

0.08

0.04

-0.075

0

…

…

…

…

…

vehicle V

0.172

0.065

0.15

0.025

Note

The number 
 of vehicles is constant and configured by the vehicles_count field, so that the observation has a fixed size. If fewer vehicles than vehicles_count are observed, the last rows are placeholders filled with zeros. The presence feature can be used to detect such cases, since it is set to 1 for any observed vehicle and 0 for placeholders.

Feature

Description


Disambiguate agents at 0 offset from non-existent agents.


World offset of ego vehicle or offset to ego vehicle on the x axis.


World offset of ego vehicle or offset to ego vehicle on the y axis.


Velocity on the x axis of vehicle.


Velocity on the y axis of vehicle.


Heading of vehicle in radians.


Trigonometric heading of vehicle.


Trigonometric heading of vehicle.


Trigonometric direction to the vehicle’s destination.


Trigonometric direction to the vehicle’s destination.


Longitudinal offset to closest lane.


Lateral offset to closest lane.


Angular offset to closest lane.

Example configuration (kinematics)
import gymnasium as gym
import highway_env

config = {
    "observation": {
        "type": "Kinematics",
        "vehicles_count": 15,
        "features": ["presence", "x", "y", "vx", "vy", "cos_h", "sin_h"],
        "features_range": {
            "x": [-100, 100],
            "y": [-100, 100],
            "vx": [-20, 20],
            "vy": [-20, 20]
        },
        "absolute": False,
        "order": "sorted"
    }
}
env = gym.make('highway-v0', config=config)
obs, info = env.reset()
print(obs)
[[ 1.          1.          0.12        1.          0.          1.
   0.        ]
 [ 1.          0.19455324 -0.12       -0.19820467  0.          1.
   0.        ]
 [ 1.          0.38056213 -0.08       -0.18073203  0.          1.
   0.        ]
 [ 1.          0.6070388  -0.08       -0.12946813  0.          1.
   0.        ]
 [ 1.          0.8196745  -0.04       -0.15922542  0.          1.
   0.        ]
 [ 1.          1.         -0.04       -0.12851745  0.          1.
   0.        ]
 [ 1.          1.         -0.12       -0.1710228   0.          1.
   0.        ]
 [ 1.          1.         -0.12       -0.10848349  0.          1.
   0.        ]
 [ 1.          1.         -0.04       -0.15112995  0.          1.
   0.        ]
 [ 1.          1.         -0.12       -0.08823852  0.          1.
   0.        ]
 [ 0.          0.          0.          0.          0.          0.
   0.        ]
 [ 0.          0.          0.          0.          0.          0.
   0.        ]
 [ 0.          0.          0.          0.          0.          0.
   0.        ]
 [ 0.          0.          0.          0.          0.          0.
   0.        ]
 [ 0.          0.          0.          0.          0.          0.
   0.        ]]
Grayscale image
The GrayscaleObservation is a 
 grayscale image of the scene, where 
 are set with the observation_shape parameter. The RGB to grayscale conversion is a weighted sum, configured by the weights parameter. Several images can be stacked with the stack_size parameter, as is customary with image observations.

Example configuration (grayscale image)
from matplotlib import pyplot as plt
%matplotlib inline
config = {
    "observation": {
        "type": "GrayscaleObservation",
        "observation_shape": (128, 64),
        "stack_size": 4,
        "weights": [0.2989, 0.5870, 0.1140],  # weights for RGB conversion
        "scaling": 1.75,
    },
    "policy_frequency": 2
}
env = gym.make('highway-v0', config=config)
obs, info = env.reset()

fig, axes = plt.subplots(ncols=4, figsize=(12, 5))
for i, ax in enumerate(axes.flat):
    ax.imshow(obs[i, ...].T, cmap=plt.get_cmap('gray'))
plt.show()
../_images/index_1_0.png
Illustration of the stack mechanism
We illustrate the stack update by performing three steps in the environment.

for _ in range(3):
    obs, reward, done, truncated, info = env.step(env.unwrapped.action_type.actions_indexes["IDLE"])

    fig, axes = plt.subplots(ncols=4, figsize=(12, 5))
    for i, ax in enumerate(axes.flat):
        ax.imshow(obs[i, ...].T, cmap=plt.get_cmap('gray'))
plt.show()
../_images/index_2_0.png ../_images/index_2_1.png ../_images/index_2_2.png
Occupancy grid
The OccupancyGridObservation is a 
 array, that represents a grid of shape 
 discretising the space 
 around the ego-vehicle in uniform rectangle cells. Each cell is described by 
 features, listed in the "features" configuration field. The grid size and resolution is defined by the grid_size and grid_steps configuration fields.

For instance, the channel corresponding to the presence feature may look like this:

presence feature: one vehicle is close to the north, and one is farther to the east.
0

0

0

0

0

0

0

1

0

0

0

0

0

0

1

0

0

0

0

0

0

0

0

0

0

The corresponding 
 feature may look like this:

 feature: the north vehicle drives at the same speed as the ego-vehicle, and the east vehicle a bit slower
0

0

0

0

0

0

0

0

0

0

0

0

0

0

-0.1

0

0

0

0

0

0

0

0

0

0

Example configuration (occupancy grid)
"observation": {
    "type": "OccupancyGrid",
    "vehicles_count": 15,
    "features": ["presence", "x", "y", "vx", "vy", "cos_h", "sin_h"],
    "features_range": {
        "x": [-100, 100],
        "y": [-100, 100],
        "vx": [-20, 20],
        "vy": [-20, 20]
    },
    "grid_size": [[-27.5, 27.5], [-27.5, 27.5]],
    "grid_step": [5, 5],
    "absolute": False
}
Time to collision
The TimeToCollisionObservation is a 
 array, that represents the predicted time-to-collision of observed vehicles on the same road as the ego-vehicle. These predictions are performed for 
 different values of the ego-vehicle speed, 
 lanes on the road around the current lane, and represented as one-hot encodings over 
 discretised time values (bins), with 1s steps.

For instance, consider a vehicle at 25m on the right-lane of the ego-vehicle and driving at 15 m/s. Using 
, with ego-speed of {
 m/s, 
 m/s and 
 m/s}, the predicted time-to-collisions are 
 and the corresponding observation is

$15$ m/s
0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

$20$ m/s
0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

1

0

0

0

0

0

$25$ m/s
0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

0

1

0

0

0

0

0

0

0

The top row corresponds to the left-lane, the middle row corresponds to the lane where ego-vehicle is located, and the bottom row to the right-lane.

Example configuration (time to collision)
"observation": {
    "type": "TimeToCollision"
    "horizon": 10
},
Lidar
The LidarObservation divides the space around the vehicle into angular sectors, and returns an array with one row per angular sector and two columns:

distance to the nearest collidable object (vehicles or obstacles)

component of the objects’s relative velocity along that direction

The angular sector of index 0 corresponds to an angle 0 (east), and then each index/sector increases the angle (south, west, north).

For example, for a grid of 8 cells, an obstacle 10 meters away in the south and moving towards the north at 1m/s would lead to the following observation:

the Lidar observation
0

0

0

0

10

-1

0

0

0

0

0

0

0

0

0

0

Here is an example of what the distance grid may look like in the parking env:

env = gym.make(
    'parking-v0',
    render_mode='rgb_array',
    config={
        "observation": {
            "type": "LidarObservation",
            "cells": 128,
        },
        "vehicles_count": 3,
    })
env.reset()

plt.imshow(env.render())
plt.show()
../_images/index_3_0.png
You can configure the number of cells in the angular grid with the cells parameter, the maximum range with maximum_range, and if you enable normalize, then distances and relative speeds are both divided by the maximum range.

Example configuration (lidar)
"observation": {
    "type": "LidarObservation",
    "cells": 128,
    "maximum_range": 64,
    "normalize": True,
}
LaneLidar
LaneLidarObservation, a subclass of LidarObservation, allows the agent to observe the distances to surrounding PolyLane borders as if they are walls. Instead using angular sector areas to detect nearby objects, singular rays are cast at regular intervals to detect the surrounding lane geometry.

Returns an array with one row per ray and two columns:

distance to the lane border along this ray

component of the relative velocity of the static lane border (negative of the ego-vehicle’s velocity) along the direction of the ray

Here is an example of what the rays may look like in the random-road env:

env = gym.make(
    'random-road-v0',
    render_mode='rgb_array',
    config={
        "observation": {
            "type": "LaneLidarObservation",
        },
        "generation_params": {"target_num_endpoints": 10,}
    })
env.reset()

plt.imshow(env.render())
plt.show()
/home/runner/work/HighwayEnv/HighwayEnv/.venv/lib/python3.14/site-packages/gymnasium/envs/registration.py:735: HighwayEnvExperimentalWarning: [31mhighway_env.envs:[0m The environment [<class 'highway_env.envs.random_road_env.RandomRoadEnv'>] is not yet stable in current version of HighwayEnv (1.12.2), expect breaking change in behaviour or API design.
  env = env_creator(**env_spec_kwargs)
../_images/index_4_1.png
Example configuration (LaneLidar)
"observation": {
    "type": "LaneLidarObservation",
    "cells": 128,
    "maximum_range": 64,
    "normalize": True,
}
Note

LaneLidarObservation requires that the env uses a PartitionedRoadNetwork instead of a regular RoadNetwork.

Lanes that are not PolyLanes are currently ignored by the rays.

Navigation
NavigationObservation directs the agent to the goal by providing the distance and relative heading to the next waypoint along the shortest path to the goal. If the agent strays off the calculated path, a new path is computed.

Returns a 3-element array:

distance to the next waypoint

cosine of the relative heading to the waypoint

sine of the relative heading to the waypoint

If you enable normalize, then the distance to the next waypoint is divided by distance_scale.

Example configuration (Navigation)
"observation": {
    "type": "NavigationObservation",
    "normalize": True,
    "distance_scale": 200
}
Note

Requires that the ego-vehicle has a goal attribute

RelativeGoal
RelativeGoalObservation observes the position and heading of a goal parking spot relative to the ego-vehicle.

Returns a 4-element array:

Longitudal body offset to the goal

Lateral body offset to the goal

Cosine of the heading offset between the parking spot and the ego-vehicle

Sine of the heading offset between the parking spot and the ego-vehicle

If you enable normalize, the body offsets are divided by distance_scale.

Example configuration (RelativeGoal)
"observation": {
    "type": "RelativeGoalObservation",
    "normalize": True,
    "distance_scale": 200
}
Note

Requires that the ego-vehicle has a goal attribute

Dict
The DictObservation composes several named observation types into a Gymnasium Dict space.

The environment then returns a dict of observations with those keys, which is the recommended way to combine heterogeneous sensors (for example lidar plus navigation).

Example configuration (Dict)
"observation": {
    "type": "DictObservation",
    "observation_configs": {
        "lane_lidar": {"type": "LaneLidarObservation"},
        "navigation": {"type": "NavigationObservation"},
        "relative_goal": {"type": "RelativeGoalObservation"},
        "lidar": {"type": "LidarObservation"},
    },
}
API
class highway_env.envs.common.observation.GrayscaleObservation(env: AbstractEnv, observation_shape: tuple[int, int], stack_size: int, weights: list[float], scaling: float | None = None, centering_position: list[float] | None = None, **kwargs)[source]
An observation class that collects directly what the simulator renders.

Also stacks the collected frames as in the nature DQN. The observation shape is C x W x H.

Specific keys are expected in the configuration dictionary passed. Example of observation dictionary in the environment config:

"observation": {
    "type": "GrayscaleObservation",
    "observation_shape": (84, 84)
    "stack_size": 4,
    "weights": [0.2989, 0.5870, 0.1140],  # weights for RGB conversion,
}
space() → Box[source]
Get the observation space.

observe() → ndarray[source]
Get an observation of the environment state.

class highway_env.envs.common.observation.KinematicObservation(env: AbstractEnv, features: list[str] | None = None, vehicles_count: int = 5, features_range: dict[str, list[float]] | None = None, absolute: bool = False, order: str = 'sorted', normalize: bool = True, clip: bool = True, see_behind: bool = False, observe_intentions: bool = False, include_obstacles: bool = True, **kwargs)[source]
Observe the kinematics of nearby vehicles.

Parameters:
env – The environment to observe

features – Names of features used in the observation

vehicles_count – Number of observed vehicles

features_range – a dict mapping a feature name to [min, max] values

absolute – Use absolute coordinates

order – Order of observed vehicles. Values: sorted, shuffled

normalize – Should the observation be normalized

clip – Should the value be clipped in the desired range

see_behind – Should the observation contains the vehicles behind

observe_intentions – Observe the destinations of other vehicles

space() → Box[source]
Get the observation space.

normalize_obs(df: DataFrame) → DataFrame[source]
Normalize the observation values.

For now, assume that the road is straight along the x axis. :param Dataframe df: observation data

observe() → ndarray[source]
Get an observation of the environment state.

class highway_env.envs.common.observation.OccupancyGridObservation(env: AbstractEnv, features: list[str] | None = None, grid_size: tuple[tuple[float, float], tuple[float, float]] | None = None, grid_step: tuple[float, float] | None = None, features_range: dict[str, list[float]] | None = None, absolute: bool = False, align_to_vehicle_axes: bool = False, clip: bool = True, as_image: bool = False, **kwargs)[source]
Observe an occupancy grid of nearby vehicles.

Parameters:
env – The environment to observe

features – Names of features used in the observation

grid_size – real world size of the grid [[min_x, max_x], [min_y, max_y]]

grid_step – steps between two cells of the grid [step_x, step_y]

features_range – a dict mapping a feature name to [min, max] values

absolute – use absolute or relative coordinates

align_to_vehicle_axes – if True, the grid axes are aligned with vehicle axes. Else, they are aligned with world axes.

clip – clip the observation in [-1, 1]

space() → Box[source]
Get the observation space.

normalize(df: DataFrame) → DataFrame[source]
Normalize the observation values.

For now, assume that the road is straight along the x axis. :param Dataframe df: observation data

observe() → ndarray[source]
Get an observation of the environment state.

pos_to_index(position: ndarray | Sequence[float], relative: bool = False) → tuple[int, int][source]
Convert a world position to a grid cell index

If align_to_vehicle_axes the cells are in the vehicle’s frame, otherwise in the world frame.

Parameters:
position – a world position

relative – whether the position is already relative to the observer’s position

Returns:
the pair (i,j) of the cell index

fill_road_layer_by_lanes(layer_index: int, lane_perception_distance: float = 100) → None[source]
A layer to encode the onroad (1) / offroad (0) information

Here, we iterate over lanes and regularly placed waypoints on these lanes to fill the corresponding cells. This approach is faster if the grid is large and the road network is small.

Parameters:
layer_index – index of the layer in the grid

lane_perception_distance – lanes are rendered +/- this distance from vehicle location

fill_road_layer_by_cell(layer_index) → None[source]
A layer to encode the onroad (1) / offroad (0) information

In this implementation, we iterate the grid cells and check whether the corresponding world position at the center of the cell is onroad/offroad. This approach is faster if the grid is small and the road network large.

class highway_env.envs.common.observation.KinematicsGoalObservation(env: AbstractEnv, scales: list[float], **kwargs)[source]
Parameters:
env – The environment to observe

features – Names of features used in the observation

vehicles_count – Number of observed vehicles

features_range – a dict mapping a feature name to [min, max] values

absolute – Use absolute coordinates

order – Order of observed vehicles. Values: sorted, shuffled

normalize – Should the observation be normalized

clip – Should the value be clipped in the desired range

see_behind – Should the observation contains the vehicles behind

observe_intentions – Observe the destinations of other vehicles

space() → spaces.Dict[str, spaces.Box][source]
Get the observation space.

observe() → dict[str, ndarray][source]
Get an observation of the environment state.

class highway_env.envs.common.observation.TupleObservation(env: AbstractEnv, observation_configs: list[dict], **kwargs)[source]
Compose several unnamed observation types into a tuple.

space() → Tuple[source]
Get the observation space.

observe() → tuple[source]
Get an observation of the environment state.

class highway_env.envs.common.observation.DictObservation(env: AbstractEnv, observation_configs: dict[str, dict], **kwargs)[source]
Compose several named observation types into a dict.

space() → Dict[source]
Get the observation space.

observe() → dict[str, Any][source]
Get an observation of the environment state.

class highway_env.envs.common.observation.ExitObservation(env: AbstractEnv, features: list[str] | None = None, vehicles_count: int = 5, features_range: dict[str, list[float]] | None = None, absolute: bool = False, order: str = 'sorted', normalize: bool = True, clip: bool = True, see_behind: bool = False, observe_intentions: bool = False, include_obstacles: bool = True, **kwargs)[source]
Specific to exit_env, observe the distance to the next exit lane as part of a KinematicObservation.

Parameters:
env – The environment to observe

features – Names of features used in the observation

vehicles_count – Number of observed vehicles

features_range – a dict mapping a feature name to [min, max] values

absolute – Use absolute coordinates

order – Order of observed vehicles. Values: sorted, shuffled

normalize – Should the observation be normalized

clip – Should the value be clipped in the desired range

see_behind – Should the observation contains the vehicles behind

observe_intentions – Observe the destinations of other vehicles

observe() → ndarray[source]
Get an observation of the environment state.

class highway_env.envs.common.observation.LidarObservation(env, cells: int = 16, maximum_range: float = 60, normalize: bool = True, **kwargs)[source]
Observe nearby vehicles and solid objects by simulating a LiDAR sensor array.

This observation type divides the space around the vehicle into angular sectors, and returns an array with one row per angular sector and two columns: - distance to the nearest collidable object (vehicles or obstacles) - component of the objects’s relative velocity along that direction

The angular sector of index 0 corresponds to an angle 0 (east), and then each index/sector increases the angle (east, south, west, north).

Parameters:
env – The environment to observe

cells – Number of angular sectors

maximum_range – Maximum sensor range

normalize – Divide distance and relative speed by maximum_range

space() → Box[source]
Get the observation space.

observe() → ndarray[source]
Get an observation of the environment state.

class highway_env.envs.common.observation.LaneLidarObservation(env, cells: int = 16, maximum_range: float = 60, normalize: bool = True, **kwargs)[source]
Allows the agent to directly observe the surrounding lane borders as if they were walls.

Requires a PartitionedRoadNetwork. Ignores non-PolyLanes.

Parameters:
env – The environment to observe

cells – Number of angular sectors

maximum_range – Maximum sensor range

normalize – Divide distance and relative speed by maximum_range

trace(origin: ndarray, origin_velocity: ndarray) → ndarray[source]
Casts rays to observe distances to lanes.

class highway_env.envs.common.observation.NavigationObservation(env: AbstractEnv, normalize=True, distance_scale=100, **kwargs)[source]
Directs the agent to the next waypoint along the shortest path to the goal.

[distance_to_waypoint, cos(delta_heading), sin(delta_heading)]

space() → Box[source]
Get the observation space.

observe() → ndarray[source]
Get an observation of the environment state.

create_new_path() → None[source]
Computes the shortest path from our start lane to the goal lane

get_waypoint() → ndarray[source]
Computes the waypoint that denotes which path to take at an intersection

update_next_node() → None[source]
Computes which intersection to drive towards next.

class highway_env.envs.common.observation.RelativeGoalObservation(env: AbstractEnv, normalize: bool = True, distance_scale: float = 100.0, **kwargs)[source]
Observes the position and heading of a goal parking spot relative to the agent’s own position and heading.

[longitudinal offset, lateral offset, cos(delta_heading), sin(delta_heading)]

observer_vehicle must have a .goal attribute (a RoadObject with .position and .heading)

Parameters:
normalize – if True, divide positional offsets by position_scale

position_scale – normalization divisor for dx_body and dy_body

space() → Box[source]
Get the observation space.

observe() → ndarray[source]
Get an observation of the environment state.

Actions
Similarly to observations, several types of actions can be used in every environment. They are defined in the action module. Each environment comes with a default action type, which can be changed or customised using environment configurations. For instance,

import gymnasium as gym

env = gym.make('highway-v0', config={
    "action": {
        "type": "ContinuousAction"
    }
})
Continuous Actions
The ContinuousAction type allows the agent to directly set the low-level controls of the vehicle kinematics, namely the throttle 
 and steering angle 
.

import gymnasium as gym

env = gym.make('highway-v0', config={
    "action": {
        "type": "ContinuousAction"
    }
})
Note

The control of throttle and steering can be enabled or disabled through the longitudinal and lateral configurations, respectively. Thus, the action space can be either 1D or 2D.

Discrete Actions
The DiscreteAction is a uniform quantization of the ContinuousAction above.

import gymnasium as gym

env = gym.make('highway-v0', config={
    "action": {
        "type": "DiscreteAction"
    }
})
The actions_per_axis parameter allows to set the quantization step. Similarly to continuous actions, the longitudinal and lateral axis can be enabled or disabled separately.

Discrete Meta-Actions
The DiscreteMetaAction type adds a layer of speed and steering controllers on top of the continuous low-level control, so that the ego-vehicle can automatically follow the road at a desired velocity. Then, the available meta-actions consist in changing the target lane and speed that are used as setpoints for the low-level controllers.

import gymnasium as gym

env = gym.make('highway-v0', config={
    "action": {
        "type": "DiscreteMetaAction"
    }
})
The full corresponding action space is defined in ACTIONS_ALL

ACTIONS_ALL = {
        0: 'LANE_LEFT',
        1: 'IDLE',
        2: 'LANE_RIGHT',
        3: 'FASTER',
        4: 'SLOWER'
    }
Some of these actions might not be always available (lane changes at the edges of the roads, or accelerating/decelrating beyond the maximum/minimum velocity), and the list of available actions can be accessed with get_available_actions() method. Taking an unavailable action is equivalent to taking the IDLE action.

Similarly to continuous actions, the longitudinal (speed changes) and lateral (lane changes) actions can be disabled separately through the longitudinal and lateral parameters. For instance, in the default configuration of the intersection environment, only the speed is controlled by the agent, while the lateral control of the vehicle is automatically performed by a steering controller to track a desired lane.

Manual control
The environments can be used as a simulation:

env = gym.make("highway-v0", config={
    "manual_control": True
})
env.reset()
done = False
while not done:
    env.step(env.action_space.sample())  # with manual control, these actions are ignored
The ego-vehicle is controlled by directional arrows keys, as defined in EventHandler

API
class highway_env.envs.common.action.ActionType(env: AbstractEnv, **kwargs)[source]
A type of action specifies its definition space, and how actions are executed in the environment

space() → Space[source]
The action space.

property vehicle_class: Callable
The class of a vehicle able to execute the action.

Must return a subclass of highway_env.vehicle.kinematics.Vehicle.

act(action: int | ndarray) → None[source]
Execute the action on the ego-vehicle.

Most of the action mechanics are actually implemented in vehicle.act(action), where vehicle is an instance of the specified highway_env.envs.common.action.ActionType.vehicle_class. Must some pre-processing can be applied to the action based on the ActionType configurations.

Parameters:
action – the action to execute

get_available_actions()[source]
For discrete action space, return the list of available actions.

property controlled_vehicle
The vehicle acted upon.

If not set, the first controlled vehicle is used by default.

class highway_env.envs.common.action.ContinuousAction(env: AbstractEnv, acceleration_range: tuple[float, float] | None = None, steering_range: tuple[float, float] | None = None, speed_range: tuple[float, float] | None = None, longitudinal: bool = True, lateral: bool = True, dynamical: bool = False, clip: bool = True, **kwargs)[source]
An continuous action space for throttle and/or steering angle.

If both throttle and steering are enabled, they are set in this order: [throttle, steering]

The space intervals are always [-1, 1], but are mapped to throttle/steering intervals through configurations.

Create a continuous action space.

Parameters:
env – the environment

acceleration_range – the range of acceleration values [m/s²]

steering_range – the range of steering values [rad]

speed_range – the range of reachable speeds [m/s]

longitudinal – enable throttle control

lateral – enable steering control

dynamical – whether to simulate dynamics (i.e. friction) rather than kinematics

clip – clip action to the defined range

ACCELERATION_RANGE = (-5, 5.0)
[-x, x], in m/s².

Type:
Acceleration range

STEERING_RANGE = (-0.7853981633974483, 0.7853981633974483)
[-x, x], in rad.

Type:
Steering angle range

space() → Box[source]
The action space.

property vehicle_class: Callable
The class of a vehicle able to execute the action.

Must return a subclass of highway_env.vehicle.kinematics.Vehicle.

act(action: ndarray) → None[source]
Execute the action on the ego-vehicle.

Most of the action mechanics are actually implemented in vehicle.act(action), where vehicle is an instance of the specified highway_env.envs.common.action.ActionType.vehicle_class. Must some pre-processing can be applied to the action based on the ActionType configurations.

Parameters:
action – the action to execute

class highway_env.envs.common.action.DiscreteAction(env: AbstractEnv, acceleration_range: tuple[float, float] | None = None, steering_range: tuple[float, float] | None = None, longitudinal: bool = True, lateral: bool = True, dynamical: bool = False, clip: bool = True, actions_per_axis: int = 3, speed_range: tuple[float, float] | None = None, **kwargs)[source]
Create a continuous action space.

Parameters:
env – the environment

acceleration_range – the range of acceleration values [m/s²]

steering_range – the range of steering values [rad]

speed_range – the range of reachable speeds [m/s]

longitudinal – enable throttle control

lateral – enable steering control

dynamical – whether to simulate dynamics (i.e. friction) rather than kinematics

clip – clip action to the defined range

space() → Discrete[source]
The action space.

act(action: int) → None[source]
Execute the action on the ego-vehicle.

Most of the action mechanics are actually implemented in vehicle.act(action), where vehicle is an instance of the specified highway_env.envs.common.action.ActionType.vehicle_class. Must some pre-processing can be applied to the action based on the ActionType configurations.

Parameters:
action – the action to execute

class highway_env.envs.common.action.DiscreteMetaAction(env: AbstractEnv, longitudinal: bool = True, lateral: bool = True, target_speeds: Vector | None = None, **kwargs)[source]
An discrete action space of meta-actions: lane changes, and cruise control set-point.

Create a discrete action space of meta-actions.

Parameters:
env – the environment

longitudinal – include longitudinal actions

lateral – include lateral actions

target_speeds – the list of speeds the vehicle is able to track

ACTIONS_ALL = {0: 'LANE_LEFT', 1: 'IDLE', 2: 'LANE_RIGHT', 3: 'FASTER', 4: 'SLOWER'}
A mapping of action indexes to labels.

ACTIONS_LONGI = {0: 'SLOWER', 1: 'IDLE', 2: 'FASTER'}
A mapping of longitudinal action indexes to labels.

ACTIONS_LAT = {0: 'LANE_LEFT', 1: 'IDLE', 2: 'LANE_RIGHT'}
A mapping of lateral action indexes to labels.

space() → Space[source]
The action space.

property vehicle_class: Callable
The class of a vehicle able to execute the action.

Must return a subclass of highway_env.vehicle.kinematics.Vehicle.

act(action: int | ndarray) → None[source]
Execute the action on the ego-vehicle.

Most of the action mechanics are actually implemented in vehicle.act(action), where vehicle is an instance of the specified highway_env.envs.common.action.ActionType.vehicle_class. Must some pre-processing can be applied to the action based on the ActionType configurations.

Parameters:
action – the action to execute

get_available_actions() → list[int][source]
Get the list of currently available actions.

Lane changes are not available on the boundary of the road, and speed changes are not available at maximal or minimal speed.

Returns:
the list of available actions

class highway_env.envs.common.action.MultiAgentAction(env: AbstractEnv, action_config: dict, **kwargs)[source]
space() → Space[source]
The action space.

property vehicle_class: Callable
The class of a vehicle able to execute the action.

Must return a subclass of highway_env.vehicle.kinematics.Vehicle.

act(action: int | ndarray) → None[source]
Execute the action on the ego-vehicle.

Most of the action mechanics are actually implemented in vehicle.act(action), where vehicle is an instance of the specified highway_env.envs.common.action.ActionType.vehicle_class. Must some pre-processing can be applied to the action based on the ActionType configurations.

Parameters:
action – the action to execute

get_available_actions()[source]
For discrete action space, return the list of available actions.

Next
Dynamics
The dynamics of every environment describes how vehicles move and behave through time. There are two important sections that affect these dynamics: the description of the roads, and the vehicle physics and behavioral models.

Roads
A Road is composed of a RoadNetwork and a list of Vehicle.

Lane
Road
Neighbour vehicles
Road regulation
Procedural Generation
Vehicles
Kinematics
Control
Behavior

Lane
The geometry of lanes are described by AbstractLane objects, as a parametrized center line curve, providing a local coordinate system.

Conversions between the (longi, lat) coordinates in the Frenet frame and the global 
 coordinates are ensured by the position() and local_coordinates() methods.

The main implementations are:

StraightLane

SineLane

CircularLane

API
class highway_env.road.lane.AbstractLane[source]
A lane on the road, described by its central curve.

metaclass__
alias of ABCMeta

abstract position(longitudinal: float, lateral: float) → ndarray[source]
Convert local lane coordinates to a world position.

Parameters:
longitudinal – longitudinal lane coordinate [m]

lateral – lateral lane coordinate [m]

Returns:
the corresponding world position [m]

abstract local_coordinates(position: ndarray) → tuple[float, float][source]
Convert a world position to local lane coordinates.

Parameters:
position – a world position [m]

Returns:
the (longitudinal, lateral) lane coordinates [m]

abstract heading_at(longitudinal: float) → float[source]
Get the lane heading at a given longitudinal lane coordinate.

Parameters:
longitudinal – longitudinal lane coordinate [m]

Returns:
the lane heading [rad]

abstract width_at(longitudinal: float) → float[source]
Get the lane width at a given longitudinal lane coordinate.

Parameters:
longitudinal – longitudinal lane coordinate [m]

Returns:
the lane width [m]

classmethod from_config(config: dict)[source]
Create lane instance from config

Parameters:
config – json dict with lane parameters

abstract to_config() → dict[source]
Write lane parameters to dict which can be serialized to json

Returns:
dict of lane parameters

on_lane(position: ndarray, longitudinal: float = None, lateral: float = None, margin: float = 0) → bool[source]
Whether a given world position is on the lane.

Parameters:
position – a world position [m]

longitudinal – (optional) the corresponding longitudinal lane coordinate, if known [m]

lateral – (optional) the corresponding lateral lane coordinate, if known [m]

margin – (optional) a supplementary margin around the lane width

Returns:
is the position on the lane?

is_reachable_from(position: ndarray) → bool[source]
Whether the lane is reachable from a given world position

Parameters:
position – the world position [m]

Returns:
is the lane reachable?

distance(position: ndarray)[source]
Compute the L1 distance [m] from a position to the lane.

distance_with_heading(position: ndarray, heading: float | None, heading_weight: float = 1.0)[source]
Compute a weighted distance in position and heading to the lane.

local_angle(heading: float, long_offset: float)[source]
Compute non-normalised angle of heading to the lane.

class highway_env.road.lane.LineType(*values)[source]
A lane side line type.

class highway_env.road.lane.StraightLane(start: ndarray | Sequence[float], end: ndarray | Sequence[float], width: float = AbstractLane.DEFAULT_WIDTH, line_types: tuple[LineType, LineType] = None, forbidden: bool = False, speed_limit: float = 20, priority: int = 0)[source]
A lane going in straight line.

New straight lane.

Parameters:
start – the lane starting position [m]

end – the lane ending position [m]

width – the lane width [m]

line_types – the type of lines on both sides of the lane

forbidden – is changing to this lane forbidden

priority – priority level of the lane, for determining who has right of way

position(longitudinal: float, lateral: float) → ndarray[source]
Convert local lane coordinates to a world position.

Parameters:
longitudinal – longitudinal lane coordinate [m]

lateral – lateral lane coordinate [m]

Returns:
the corresponding world position [m]

heading_at(longitudinal: float) → float[source]
Get the lane heading at a given longitudinal lane coordinate.

Parameters:
longitudinal – longitudinal lane coordinate [m]

Returns:
the lane heading [rad]

width_at(longitudinal: float) → float[source]
Get the lane width at a given longitudinal lane coordinate.

Parameters:
longitudinal – longitudinal lane coordinate [m]

Returns:
the lane width [m]

local_coordinates(position: ndarray) → tuple[float, float][source]
Convert a world position to local lane coordinates.

Parameters:
position – a world position [m]

Returns:
the (longitudinal, lateral) lane coordinates [m]

classmethod from_config(config: dict)[source]
Create lane instance from config

Parameters:
config – json dict with lane parameters

to_config() → dict[source]
Write lane parameters to dict which can be serialized to json

Returns:
dict of lane parameters

class highway_env.road.lane.SineLane(start: ndarray | Sequence[float], end: ndarray | Sequence[float], amplitude: float, pulsation: float, phase: float, width: float = StraightLane.DEFAULT_WIDTH, line_types: list[LineType] = None, forbidden: bool = False, speed_limit: float = 20, priority: int = 0)[source]
A sinusoidal lane.

New sinusoidal lane.

Parameters:
start – the lane starting position [m]

end – the lane ending position [m]

amplitude – the lane oscillation amplitude [m]

pulsation – the lane pulsation [rad/m]

phase – the lane initial phase [rad]

position(longitudinal: float, lateral: float) → ndarray[source]
Convert local lane coordinates to a world position.

Parameters:
longitudinal – longitudinal lane coordinate [m]

lateral – lateral lane coordinate [m]

Returns:
the corresponding world position [m]

heading_at(longitudinal: float) → float[source]
Get the lane heading at a given longitudinal lane coordinate.

Parameters:
longitudinal – longitudinal lane coordinate [m]

Returns:
the lane heading [rad]

local_coordinates(position: ndarray) → tuple[float, float][source]
Convert a world position to local lane coordinates.

Parameters:
position – a world position [m]

Returns:
the (longitudinal, lateral) lane coordinates [m]

classmethod from_config(config: dict)[source]
Create lane instance from config

Parameters:
config – json dict with lane parameters

to_config() → dict[source]
Write lane parameters to dict which can be serialized to json

Returns:
dict of lane parameters

class highway_env.road.lane.CircularLane(center: ndarray | Sequence[float], radius: float, start_phase: float, end_phase: float, clockwise: bool = True, width: float = AbstractLane.DEFAULT_WIDTH, line_types: list[LineType] = None, forbidden: bool = False, speed_limit: float = 20, priority: int = 0)[source]
A lane going in circle arc.

position(longitudinal: float, lateral: float) → ndarray[source]
Convert local lane coordinates to a world position.

Parameters:
longitudinal – longitudinal lane coordinate [m]

lateral – lateral lane coordinate [m]

Returns:
the corresponding world position [m]

heading_at(longitudinal: float) → float[source]
Get the lane heading at a given longitudinal lane coordinate.

Parameters:
longitudinal – longitudinal lane coordinate [m]

Returns:
the lane heading [rad]

width_at(longitudinal: float) → float[source]
Get the lane width at a given longitudinal lane coordinate.

Parameters:
longitudinal – longitudinal lane coordinate [m]

Returns:
the lane width [m]

local_coordinates(position: ndarray) → tuple[float, float][source]
Convert a world position to local lane coordinates.

Parameters:
position – a world position [m]

Returns:
the (longitudinal, lateral) lane coordinates [m]

classmethod from_config(config: dict)[source]
Create lane instance from config

Parameters:
config – json dict with lane parameters

to_config() → dict[source]
Write lane parameters to dict which can be serialized to json

Returns:
dict of lane parameters

class highway_env.road.lane.PolyLaneFixedWidth(lane_points: list[tuple[float, float]], width: float = AbstractLane.DEFAULT_WIDTH, line_types: tuple[LineType, LineType] = None, forbidden: bool = False, speed_limit: float = 20, priority: int = 0)[source]
A fixed-width lane defined by a set of points and approximated with a 2D Hermite polynomial.

position(longitudinal: float, lateral: float) → ndarray[source]
Convert local lane coordinates to a world position.

Parameters:
longitudinal – longitudinal lane coordinate [m]

lateral – lateral lane coordinate [m]

Returns:
the corresponding world position [m]

local_coordinates(position: ndarray) → tuple[float, float][source]
Convert a world position to local lane coordinates.

Parameters:
position – a world position [m]

Returns:
the (longitudinal, lateral) lane coordinates [m]

heading_at(longitudinal: float) → float[source]
Get the lane heading at a given longitudinal lane coordinate.

Parameters:
longitudinal – longitudinal lane coordinate [m]

Returns:
the lane heading [rad]

width_at(longitudinal: float) → float[source]
Get the lane width at a given longitudinal lane coordinate.

Parameters:
longitudinal – longitudinal lane coordinate [m]

Returns:
the lane width [m]

classmethod from_config(config: dict)[source]
Create lane instance from config

Parameters:
config – json dict with lane parameters

to_config() → dict[source]
Write lane parameters to dict which can be serialized to json

Returns:
dict of lane parameters

class highway_env.road.lane.PolyLane(lane_points: list[ndarray[2, floating]], left_boundary_points: list[ndarray[2, floating]], right_boundary_points: list[ndarray[2, floating]], line_types: tuple[LineType, LineType] = None, forbidden: bool = False, speed_limit: float = 20, priority: int = 0)[source]
A lane defined by a set of points and approximated with a 2D Hermite polynomial.

width_at(longitudinal: float) → float[source]
Get the lane width at a given longitudinal lane coordinate.

Parameters:
longitudinal – longitudinal lane coordinate [m]

Returns:
the lane width [m]

to_config() → dict[source]
Write lane parameters to dict which can be serialized to json

Returns:
dict of lane parameters

Road
A Road is composed of a RoadNetwork and a list of Vehicle.

The RoadNetwork describes the topology of the road infrastructure as a graph, where edges represent lanes and nodes represent intersections. It contains a graph dictionary which stores the AbstractLane geometries by their LaneIndex. A LaneIndex is a tuple containing:

a string identifier of a starting position

a string identifier of an ending position

an integer giving the index of the described lane, in the (unique) road from the starting to the ending position

For instance, the geometry of the second lane in the road going from the "lab" to the "pub" can be obtained by:

lane = road.road_network.graph["lab"]["pub"][1]
The actual positions of the lab and the pub are defined in the lane```geometry object.

Neighbour vehicles
Each Road exposes neighbour_vehicles() to find the preceding and following vehicles on a lane. By default, the search is limited to the current lane segment; when neighbour_vehicles_connected_lanes is enabled, connected next and previous segments are included. See Neighbour vehicles for the full description, environment version mapping, and a visual comparison.

PartitionedRoadNetwork
A PartitionedRoadNetwork is a type of RoadNetwork which supports the partitioning of lanes into grids for significantly faster proximal checks.

Partitioning is done as lanes are added to update a mapping from grid cells to the indices of lanes who pass through them.

The class assumes that lanes will not be removed or be changed in any way after being added.

API
class highway_env.road.road.Road(network: RoadNetwork = None, vehicles: list[kinematics.Vehicle] = None, road_objects: list[objects.RoadObject] = None, np_random: np.random.RandomState = None, record_history: bool = False, neighbour_vehicles_connected_lanes: bool = False)[source]
A road is a set of lanes, and a set of vehicles driving on these lanes.

New road.

Parameters:
network – the road network describing the lanes

vehicles – the vehicles driving on the road

road_objects – the objects on the road including obstacles and landmarks

np_random (np.random.RandomState) – a random number generator for vehicle behaviour

record_history – whether the recent trajectories of vehicles should be recorded for display

neighbour_vehicles_connected_lanes – whether to search connected lane segments for neighbours

act() → None[source]
Decide the actions of each entity on the road.

step(dt: float) → None[source]
Step the dynamics of each entity on the road.

Parameters:
dt – timestep [s]

neighbour_vehicles(vehicle: kinematics.Vehicle, lane_index: LaneIndex = None) → tuple[kinematics.Vehicle | None, kinematics.Vehicle | None][source]
Find the preceding and following vehicles of a given vehicle.

When neighbour_vehicles_connected_lanes is enabled, connected next/previous lane segments are also searched so vehicles near segment boundaries are detected.

Parameters:
vehicle – the vehicle whose neighbours must be found

lane_index – the lane on which to look for preceding and following vehicles. It doesn’t have to be the current vehicle lane but can also be another lane, in which case the vehicle is projected on it considering its local coordinates in the lane.

Returns:
its preceding vehicle, its following vehicle

Neighbour vehicles
The neighbour_vehicles() method finds the preceding and following vehicles of a given vehicle on a lane. It is used throughout the library — notably by IDMVehicle for MOBIL lane-change decisions. Its accuracy directly affects simulation behaviour in multi-segment environments.

Problem
Before version 1.12, neighbour_vehicles() only searched the current lane segment. Vehicles that are not in the current segment were treated as invisible, even when they were directly ahead of or behind the ego vehicle in the driving direction.

This caused incorrect behaviour near segment boundaries in environments built from several connected lanes, such as merge, exit, roundabout, racetrack, intersection, and u-turn maps. See issue #626.

../../../_images/compare_intersection_v0_v2.gif
Side-by-side comparison of intersection-v0 (left) and intersection-v2 (right).

The fix
When neighbour_vehicles_connected_lanes is enabled, the search extends to downstream and upstream connected lane segments via the road-network graph.

The behaviour is controlled by:

the neighbour_vehicles_connected_lanes flag on Road, and

the matching neighbour_vehicles_connected_lanes entry in the environment config (see default_config()).

Reproducibility and environment versions
To preserve reproducibility, existing *-v0 environment IDs keep the original same-segment neighbour search by default (neighbour_vehicles_connected_lanes=False).

New registered versions enable connected-lane search by default through ConnectedLaneNeighboursMixin. For any environment, the new behaviour can also be enabled explicitly (albeit not recommended):

env = gym.make("merge-v0", config={..., "neighbour_vehicles_connected_lanes": True})
Version mapping
Environment

Initial (legacy search)

Connected-lane search

exit

exit-v0

exit-v1

merge

merge-v0

merge-v1

roundabout

roundabout-v0, roundabout-generic-v0

roundabout-v1, roundabout-generic-v1

racetrack

racetrack-v0, racetrack-large-v0, racetrack-oval-v0

racetrack-v1, racetrack-large-v1, racetrack-oval-v1

u-turn

u-turn-v0

u-turn-v1

intersection

intersection-v0, intersection-multi-agent-v0

intersection-v2, intersection-multi-agent-v2

Note

intersection-v1 and intersection-multi-agent-v1 are unrelated to this change: they provide a continuous-action variant and a multi-agent wrapper respectively, not connected-lane neighbour search.

Demonstration
The animation below compares merge-v0 (left, original same-segment search) with merge-v1 (right, connected-lane search) running the same seed and actions side by side. When the ego vehicle passes a segment boundary, merge-v1 can detect a rear vehicle that is in the previous segment, while merge-v0 cannot. Also notice that vehicle behaviour is different even with the same seed.

../../../_images/compare_merge_v0_v1.gif
Side-by-side comparison of merge-v0 (left) and merge-v1 (right).

Overlay legend
Overlay

Meaning

Green line

Front neighbour returned by neighbour_vehicles()

Red line

Vehicle that was not detected pre-1.12

Blue line

Rear neighbour returned by neighbour_vehicles()

Yellow line

Lane segment boundary (road-network node)

Visual comparison
A pygame program has been created to demonstrate the difference:

scripts/validate/compare_neighbour_detection.py

python scripts/validate/compare_neighbour_detection.py
python scripts/validate/compare_neighbour_detection.py --env merge
python scripts/validate/compare_neighbour_detection.py --env intersection
python scripts/validate/compare_neighbour_detection.py --env racetrack-large --no-patch
python scripts/validate/compare_neighbour_detection.py --validate
python scripts/validate/compare_neighbour_detection.py --fixed-seed --steps 80
Flag

Description

--env

Environment to compare (default: merge)

--no-patch

Do not patch the left panel with the pre-1.12 implementation

--validate

Compare current legacy env against patched legacy env with pre-1.12 code

--fixed-seed

Keep the same seed across loops

--steps

Number of simulation steps per loop before resetting (default: 80)

Keyboard controls: ← rewind, → unwind / step forward, Space pause / play, Q quit.

Road regulation
A RegulatedRoad is a Road in which the behavior of vehicles take or give the right of way at an intersection based on the priority lane attribute.

On such a road, some rules are enforced:

most of the time, vehicles behave as usual;

however, they try to predict collisions with other vehicles through the is_conflict_possible() method;

when it is the case, right of way is arbitrated through the respect_priorities() method, and the yielding vehicle target velocity is set to 0 until the conflict is resolved.

API
class highway_env.road.regulation.RegulatedRoad(network: RoadNetwork = None, vehicles: list[Vehicle] = None, obstacles: list[Obstacle] = None, np_random: RandomState = None, record_history: bool = False, neighbour_vehicles_connected_lanes: bool = False)[source]
New road.

Parameters:
network – the road network describing the lanes

vehicles – the vehicles driving on the road

road_objects – the objects on the road including obstacles and landmarks

np_random (np.random.RandomState) – a random number generator for vehicle behaviour

record_history – whether the recent trajectories of vehicles should be recorded for display

neighbour_vehicles_connected_lanes – whether to search connected lane segments for neighbours

step(dt: float) → None[source]
Step the dynamics of each entity on the road.

Parameters:
dt – timestep [s]

enforce_road_rules() → None[source]
Find conflicts and resolve them by assigning yielding vehicles and stopping them.

static respect_priorities(v1: Vehicle, v2: Vehicle) → Vehicle[source]
Resolve a conflict between two vehicles by determining who should yield

Parameters:
v1 – first vehicle

v2 – second vehicle

Returns:
the yielding vehicle

Procedural Generation
Generates arbitrary road networks of any size defined by the raw boundary points of various lanes.

../../../_images/procedural-generation.png
Use
Install the optional dependency before using procedural road generation:

pip install "highway-env[random-road]"
import numpy as np

from highway_env.road.generation.generator import (
    generate_random_lanes, default_params
)
from highway_env.road.lane import PolyLane
from highway_env.road.partitioned_road import PartitionedRoadNetwork
from highway_env.road.road import LineType, Road

generation_params = default_params()
lanes = generate_random_lanes(rng = np.random.default_rng(), provided_params = generation_params)

## inside env._make_road():

# We now have a list of Lane that contains the raw geometrical boundary points
# of our road network + the nodes each lane connects to.
# We must now construct our RoadNetwork from this
net = PartitionedRoadNetwork(partition_gridsize=30)
for lane in lanes:
    real_lane = PolyLane(
        lane_points=lane.points,
        left_boundary_points=lane.left_points,
        right_boundary_points=lane.right_points,
        line_types=(LineType.CONTINUOUS, LineType.CONTINUOUS),
    )
    net.add_lane_bidirectional(lane.start, lane.end, real_lane)

self.road = Road(net)
The Generation Process
The generation process occurs in 5 distinct phases:

Random Swarm Generation

Rectification

Twist Optimization

Boundary Creation

Validation

Phase 1: Random Swarm Generation
A single ‘agent’ starts at the origin

This agent moves forward and randomly turns left/right

The path the agent takes broadly dictates the positioning of a lane

An agent may spontaneously reproduce, which creates a fork with multiple new agents to be created. Agents will die if they ram into another lane

Phase 2: Rectification
Lanes that consist of less than 3 points are destroyed

Endpoints that ram into other lanes must make a junction with the other lane. This means dividing the rammed lane into two halves at the new junction point

Neighboring endpoints that form a common junction must be made to have the same string location identifier

Looping lanes whose start and end location are the same are considered useless and are removed

Phase 3: Twist Optimization
The endpoints of multiple lanes at an intersection must properly point into each other. To ensure this happens, we twist the endpoints into an optimal configuration via gradient-descent. To twist means to make each line segment of a lane a ‘servo actuator’ that is attached to the preceding line segment, and then rotating them a fixed amount in unison

If the lane is too short to be twisted, we rotate the whole lane

Endpoints are also trimmed and squished to ensure they don’t overshoot the intersection point of other endpoints in the junction

Additionally, where there are two lanes that have the same start + end location and trace a similar path after twisting, one is removed

Phase 4: Boundary Creation
Borders are defined by a left and right sequence of points

At junctions, these borders are made to intersect at common points properly with the borders of other lanes

Dead-ends (junctions with only one endpoint) are sealed off as well by letting the right boundary point extend over to the left side

Phase 5: Validation
Mistakes in the generation process, although rare, can still occur, such as lanes that jutt into other lanes, overly narrow intersection bottlenecks, or even disjoint, unreachable clusters of road network

To combat this, every lane is checked for its traversibility. This is done by simulating small physics-based balls that are drawn to the end of the lane and are repelled by its borders. If no ball reaches the end of the lane, the lane is considered blocked. All blocked lanes are then removed from the network

The network is also checked for any separate, disjoint clusters. If there are multiple such unreachable clusters, only the largest one is retained and the rest are deleted entirely

Parameters Guide
target_num_endpoints: determines the size of the road network

forward_speed: step speed of an agent; determines how long each individual lane segment is

age_of_maturity: timesteps before an agent can replicate or die; provides a hard limit on the interval between two consecutive forks.

lane_width: lateral width of all lanes.

perlin_variation_params - Certain parameters are allowed to be continually varied across space so as to create differing regions or ‘biomes’ with differing road properties. For each of these parameters, a lower and upper bound on their value is specified. Here are these such parameters:

jitteriness - erraticity of how agents turn left/right (lower value = smoother paths)

max_turn_speed - maximum angular velocity of an agent (lower = straighter roads)

replication_chance - the tendency of forks in the road to occur (higher = denser road networks). A value of 0 will cause a generation fault. A very low value (on the order of 0.01) may also cause generation faults if the max_turn_speed is not also low (< 1.0).

spontaneous_death_chance - the tendency of spontaneous dead-ends to occur.

In addition to generation parameters, a seeded random number generator must be provided as well.

Spatial Hashing
Grid partitioning is used to reduce the computational cost of running proximity checks on large numbers of lanes. It is used throughout the generation process and is also used outside of it (specifically in LaneLidarObservation, PartitionedRoadNetwork, and RandomRoadEnv)

A set of functions that support grid partitioning is available under generation/spatial_hash.py

Visualizer
scripts/generation_visualizer.py allows each intermediate step of the generation process to be seen directly for debugging/understanding purposes.

Kinematics
The vehicles kinematics are represented in the Vehicle class by the Kinematic Bicycle Model [PAltcheDAndreaN17].

 
 
where

 is the vehicle position;

 its forward speed;

 its heading;

 is the acceleration command;

 is the slip angle at the center of gravity;

 is the front wheel angle used as a steering command.

These calculations appear in the step() method.

API
class highway_env.vehicle.kinematics.Vehicle(road: Road, position: ndarray | Sequence[float], heading: float = 0, speed: float = 0, predition_type: str = 'constant_steering')[source]
A moving vehicle on a road, and its kinematics.

The vehicle is represented by a dynamical system: a modified bicycle model. It’s state is propagated depending on its steering and acceleration actions.

Parameters:
road – the road instance where the object is placed in

position – cartesian position of object in the surface

heading – the angle from positive direction of horizontal axis

speed – cartesian speed of object in the surface

LENGTH: float = 5.0
Vehicle length [m]

WIDTH: float = 2.0
Vehicle width [m]

DEFAULT_INITIAL_SPEEDS = [23, 25]
Range for random initial speeds [m/s]

MAX_SPEED = 40.0
Maximum reachable speed [m/s]

MIN_SPEED = -40.0
Minimum reachable speed [m/s]

HISTORY_SIZE = 30
Length of the vehicle state history, for trajectory display

classmethod create_random(road: Road, speed: float = None, lane_from: str | None = None, lane_to: str | None = None, lane_id: int | None = None, spacing: float = 1) → Vehicle[source]
Create a random vehicle on the road.

The lane and /or speed are chosen randomly, while longitudinal position is chosen behind the last vehicle in the road with density based on the number of lanes.

Parameters:
road – the road where the vehicle is driving

speed – initial speed in [m/s]. If None, will be chosen randomly

lane_from – start node of the lane to spawn in

lane_to – end node of the lane to spawn in

lane_id – id of the lane to spawn in

spacing – ratio of spacing to the front vehicle, 1 being the default

Returns:
A vehicle with random position and/or speed

classmethod create_from(vehicle: Vehicle) → Vehicle[source]
Create a new vehicle from an existing one.

Only the vehicle dynamics are copied, other properties are default.

Parameters:
vehicle – a vehicle

Returns:
a new vehicle at the same dynamical state

act(action: dict | str = None) → None[source]
Store an action to be repeated.

Parameters:
action – the input action

step(dt: float) → None[source]
Propagate the vehicle state given its actions.

Integrate a modified bicycle model with a 1st-order response on the steering wheel dynamics. If the vehicle is crashed, the actions are overridden with erratic steering and braking until complete stop. The vehicle’s current lane is updated.

Parameters:
dt – timestep of integration of the model [s]

predict_trajectory(actions: list, action_duration: float, trajectory_timestep: float, dt: float) → list[Vehicle][source]
Predict the future trajectory of the vehicle given a sequence of actions.

Parameters:
actions – a sequence of future actions.

action_duration – the duration of each action.

trajectory_timestep – the duration between each save of the vehicle state.

dt – the timestep of the simulation

Returns:
the sequence of future states

Behavior
Other simulated vehicles follow simple and realistic behaviors that dictate how they accelerate and steer on the road. They are implemented in the IDMVehicle class. Both longitudinal (IDM) and lateral (MOBIL) decisions rely on neighbour_vehicles(); see Neighbour vehicles for how neighbour detection works across connected lane segments.

Longitudinal Behavior
The acceleration of the vehicle is given by the Intelligent Driver Model (IDM) from [THH00].

 
 
 
 
where 
 is the vehicle velocity, 
 is the distance to its front vehicle. The dynamics are parametrised by:

 the desired velocity, as target_velocity

 the desired time gap, as TIME_WANTED

 the jam distance, as DISTANCE_WANTED

 the maximum acceleration and deceleration, as COMFORT_ACC_MAX and COMFORT_ACC_MIN

 the velocity exponent, as DELTA

It is implemented in acceleration() method.

Lateral Behavior
The discrete lane change decisions are given by the Minimizing Overall Braking Induced by Lane change (MOBIL) model from [KTH07]. According to this model, a vehicle decides to change lane when:

it is safe (do not cut-in):

there is an incentive (for the ego-vehicle and possibly its followers):

 
 
 
 
 
  
 
 
 
where

 is the center (ego-) vehicle, 
 is its old follower before the lane change, and 
 is its new follower after the lane change

 are the acceleration of the vehicles before and after the lane change, respectively.

 is a politeness coefficient, implemented as POLITENESS

 the acceleration gain required to trigger a lane change, implemented as LANE_CHANGE_MIN_ACC_GAIN

 the maximum braking imposed to a vehicle during a cut-in, implemented as LANE_CHANGE_MAX_BRAKING_IMPOSED

It is implemented in the mobil() method.

Note

In the LinearVehicle class, the longitudinal and lateral behaviours are approximated as linear weightings of several features, such as the distance and speed difference to the leading vehicle.

API
class highway_env.vehicle.behavior.IDMVehicle(road: Road, position: ndarray | Sequence[float], heading: float = 0, speed: float = 0, target_lane_index: tuple[str, str, int] = None, target_speed: float = None, route: list[tuple[str, str, int]] = None, enable_lane_change: bool = True, timer: float = None)[source]
A vehicle using both a longitudinal and a lateral decision policies.

Longitudinal: the IDM model computes an acceleration given the preceding vehicle’s distance and speed.

Lateral: the MOBIL model decides when to change lane by maximizing the acceleration of nearby vehicles.

Parameters:
road – the road instance where the object is placed in

position – cartesian position of object in the surface

heading – the angle from positive direction of horizontal axis

speed – cartesian speed of object in the surface

ACC_MAX = 6.0
Maximum acceleration.

COMFORT_ACC_MAX = 3.0
Desired maximum acceleration.

COMFORT_ACC_MIN = -5.0
Desired maximum deceleration.

DISTANCE_WANTED = 10.0
Desired jam distance to the front vehicle.

TIME_WANTED = 1.5
Desired time gap to the front vehicle.

DELTA = 4.0
Exponent of the velocity term.

DELTA_RANGE = [3.5, 4.5]
Range of delta when chosen randomly.

classmethod create_from(vehicle: ControlledVehicle) → IDMVehicle[source]
Create a new vehicle from an existing one.

The vehicle dynamics and target dynamics are copied, other properties are default.

Parameters:
vehicle – a vehicle

Returns:
a new vehicle at the same dynamical state

act(action: dict | str = None)[source]
Execute an action.

For now, no action is supported because the vehicle takes all decisions of acceleration and lane changes on its own, based on the IDM and MOBIL models.

Parameters:
action – the action

step(dt: float)[source]
Step the simulation.

Increases a timer used for decision policies, and step the vehicle dynamics.

Parameters:
dt – timestep

acceleration(ego_vehicle: ControlledVehicle, front_vehicle: Vehicle = None, rear_vehicle: Vehicle = None) → float[source]
Compute an acceleration command with the Intelligent Driver Model.

The acceleration is chosen so as to: - reach a target speed; - maintain a minimum safety distance (and safety time) w.r.t the front vehicle.

Parameters:
ego_vehicle – the vehicle whose desired acceleration is to be computed. It does not have to be an IDM vehicle, which is why this method is a class method. This allows an IDM vehicle to reason about other vehicles behaviors even though they may not IDMs.

front_vehicle – the vehicle preceding the ego-vehicle

rear_vehicle – the vehicle following the ego-vehicle

Returns:
the acceleration command for the ego-vehicle [m/s2]

desired_gap(ego_vehicle: Vehicle, front_vehicle: Vehicle = None, projected: bool = True) → float[source]
Compute the desired distance between a vehicle and its leading vehicle.

Parameters:
ego_vehicle – the vehicle being controlled

front_vehicle – its leading vehicle

projected – project 2D velocities in 1D space

Returns:
the desired distance between the two [m]

change_lane_policy() → None[source]
Decide when to change lane.

Based on: - frequency; - closeness of the target lane; - MOBIL model.

mobil(lane_index: tuple[str, str, int]) → bool[source]
MOBIL lane change model: Minimizing Overall Braking Induced by a Lane change

The vehicle should change lane only if: - after changing it (and/or following vehicles) can accelerate more; - it doesn’t impose an unsafe braking on its new following vehicle.

Parameters:
lane_index – the candidate lane for the change

Returns:
whether the lane change should be performed

recover_from_stop(acceleration: float) → float[source]
If stopped on the wrong lane, try a reversing maneuver.

Parameters:
acceleration – desired acceleration from IDM

Returns:
suggested acceleration to recover from being stuck

class highway_env.vehicle.behavior.LinearVehicle(road: Road, position: ndarray | Sequence[float], heading: float = 0, speed: float = 0, target_lane_index: tuple[str, str, int] = None, target_speed: float = None, route: list[tuple[str, str, int]] = None, enable_lane_change: bool = True, timer: float = None, data: dict = None)[source]
A Vehicle whose longitudinal and lateral controllers are linear with respect to parameters.

Parameters:
road – the road instance where the object is placed in

position – cartesian position of object in the surface

heading – the angle from positive direction of horizontal axis

speed – cartesian speed of object in the surface

ACCELERATION_RANGE = array([[0.15, 0.15, 1.  ],        [0.45, 0.45, 3.  ]])
STEERING_RANGE = array([[4.93      , 6.83333333],        [5.07      , 9.83333333]])
TIME_WANTED = 2.5
Desired time gap to the front vehicle.

act(action: dict | str = None)[source]
Execute an action.

For now, no action is supported because the vehicle takes all decisions of acceleration and lane changes on its own, based on the IDM and MOBIL models.

Parameters:
action – the action

acceleration(ego_vehicle: ControlledVehicle, front_vehicle: Vehicle = None, rear_vehicle: Vehicle = None) → float[source]
Compute an acceleration command with a Linear Model.

The acceleration is chosen so as to: - reach a target speed; - reach the speed of the leading (resp following) vehicle, if it is lower (resp higher) than ego’s; - maintain a minimum safety distance w.r.t the leading vehicle.

Parameters:
ego_vehicle – the vehicle whose desired acceleration is to be computed. It does not have to be an Linear vehicle, which is why this method is a class method. This allows a Linear vehicle to reason about other vehicles behaviors even though they may not Linear.

front_vehicle – the vehicle preceding the ego-vehicle

rear_vehicle – the vehicle following the ego-vehicle

Returns:
the acceleration command for the ego-vehicle [m/s2]

steering_control(target_lane_index: tuple[str, str, int]) → float[source]
Linear controller with respect to parameters.

Overrides the non-linear controller ControlledVehicle.steering_control()

Parameters:
target_lane_index – index of the lane to follow

Returns:
a steering wheel angle command [rad]

steering_features(target_lane_index: tuple[str, str, int]) → ndarray[source]
A collection of features used to follow a lane

Parameters:
target_lane_index – index of the lane to follow

Returns:
a array of features

collect_data()[source]
Store features and outputs for parameter regression.

class highway_env.vehicle.behavior.AggressiveVehicle(road: Road, position: ndarray | Sequence[float], heading: float = 0, speed: float = 0, target_lane_index: tuple[str, str, int] = None, target_speed: float = None, route: list[tuple[str, str, int]] = None, enable_lane_change: bool = True, timer: float = None, data: dict = None)[source]
Parameters:
road – the road instance where the object is placed in

position – cartesian position of object in the surface

heading – the angle from positive direction of horizontal axis

speed – cartesian speed of object in the surface

class highway_env.vehicle.behavior.DefensiveVehicle(road: Road, position: ndarray | Sequence[float], heading: float = 0, speed: float = 0, target_lane_index: tuple[str, str, int] = None, target_speed: float = None, route: list[tuple[str, str, int]] = None, enable_lane_change: bool = True, timer: float = None, data: dict = None)[source]
Parameters:
road – the road instance where the object is placed in

position – cartesian position of object in the surface

heading – the angle from positive direction of horizontal axis

speed – cartesian speed of object in the surface

Rewards
The reward function is defined in the _reward() method, overloaded in every environment.

Note

The choice of an appropriate reward function that yields realistic optimal driving behaviour is a challenging problem, that we do not address in this project. In particular, we do not wish to specify every single aspect of the expected driving behaviour inside the reward function, such as keeping a safe distance to the front vehicle. Instead, we would rather only specify a reward function as simple and straightforward as possible in order to see adequate behaviour emerge from learning. In this perspective, keeping a safe distance is optimal not for being directly rewarded but for robustness against the uncertain behaviour of the leading vehicle, which could brake at any time.

Most environments
We generally focus on two features: a vehicle should

progress quickly on the road;

avoid collisions.

Thus, the reward function is often composed of a velocity term and a collision term:

 
where 
 are the current, minimum and maximum speed of the ego-vehicle respectively, and 
 are two coefficients.

Note

Since the rewards must be bounded, and the optimal policy is invariant by scaling and shifting rewards, we choose to normalize them in the 
 range, by convention. Normalizing rewards has also been observed to be practically beneficial in deep reinforcement learning [MKS+15]. Note that we forbid negative rewards, since they may encourage the agent to prefer terminating an episode early (by causing a collision) rather than risking suffering a negative return if no satisfying trajectory can be found.

In most environments, the weight of the collision term can be configured through the collision_reward parameter.

Other weighted terms are available through the environment config, such as high_speed_reward, right_lane_reward and lane_change_reward; goal-based environments also use goal_reward (Exit) or arrived_reward (Intersection). When normalize_reward is enabled, the weighted sum is rescaled to the [0, 1] range.

Goal environments
In the Parking environment, however, the reward function must also specify the desired goal destination. Thus, the velocity term is replaced by a weighted p-norm between the agent state and the goal state.

where 
, 
, and 
. We use a p-norm rather than an Euclidean norm in order to have a narrower spike of rewards at the goal.

Next
Graphics
Environment rendering is done with pygame community edition, a maintained fork of the original pygame library.

Render modes
Warning

Since v1.12, offscreen_rendering defaults to None and is derived from render_mode. Previously, users would manually set offscreen_rendering=True for headless rendering. The associated OFFSCREEN_RENDERING environment variable is also deprecated & ignored.

HighwayEnv follows Gymnasium’s convention for render_mode:

import gymnasium as gym

# No rendering (fastest, for training with no visual information)
env = gym.make("highway-v0")

# Pixel array (for recording or pixel-based observations)
env = gym.make("highway-v0", render_mode="rgb_array")

# Visual window (for human viewing, render as fast as possible)
env = gym.make("highway-v0", render_mode="human")

# Visual window (for human viewing, at pre-set framerate)
env = gym.make("highway-v0", render_mode="human", config={"real_time_rendering": True})
render_mode

Default window

render() returns

Auto-renders on step/reset

None

No

None (warns)

No

"rgb_array"

No

np.ndarray (H,W,3)

No

"human"

Yes

None

Yes

Rendering configuration
The following config keys control rendering behavior. When offscreen_rendering is left as None (default), it would be derived from render_mode:

Config key

Default

Window

offscreen_rendering

False for "human", True otherwise

No when True, Yes when False

real_time_rendering

False

N/A

offscreen_rendering: When True, no pygame display window is created. Drawing is done to an off-screen surface only. Useful for headless servers or when you only need pixel arrays.

real_time_rendering: When True, the display is synced to render at simulation_frequency frames per second so that simulations play at real-time speed. Only has an effect when a window is shown (i.e. render_mode="human" or offscreen_rendering=False).

These can be explicitly overridden in config when needed:

# rgb_array mode but also show a window (e.g. for debugging)
env = gym.make("highway-v0", render_mode="rgb_array", config={"offscreen_rendering": False})
Window configuration
A window is created at the first call of env.render(). Its dimensions can be configured:

env = gym.make(
    "roundabout-v0",
    render_mode="human",
    config={
        "screen_width": 640,
        "screen_height": 480
    }
)
env.reset()
env.render()
World surface
The simulation is rendered in a RoadSurface pygame surface, which defines the location and zoom of the rendered location. By default, the rendered area is always centered on the ego-vehicle. Its initial scale and offset can be set with the "scaling" and "centering_position" configurations, and can also be updated during simulation using the O,L keys and K,M keys, respectively.

Scene graphics
Roads are rendered in the RoadGraphics class.

Vehicles are rendered in the VehicleGraphics class.

API
class highway_env.envs.common.graphics.EnvViewer(env: AbstractEnv, config: dict | None = None)[source]
A viewer to render a highway driving environment.

set_agent_display(agent_display: Callable) → None[source]
Set a display callback provided by an agent

So that they can render their behaviour on a dedicated agent surface, or even on the simulation surface.

Parameters:
agent_display – a callback provided by the agent to display on surfaces

set_agent_action_sequence(actions: list[Action]) → None[source]
Set the sequence of actions chosen by the agent, so that it can be displayed

Parameters:
actions – list of action, following the env’s action space specification

handle_events() → None[source]
Handle pygame events by forwarding them to the display and environment vehicle.

display() → None[source]
Display the road and vehicles on a pygame window.

get_image() → ndarray[source]
The rendered image as a rgb array.

Gymnasium’s channel convention is H x W x C

window_position() → ndarray[source]
the world position of the center of the displayed window.

close() → None[source]
Close the pygame window.

class highway_env.road.graphics.WorldSurface(size: tuple[int, int], flags: object, surf: Surface)[source]
A pygame Surface implementing a local coordinate system so that we can move and zoom in the displayed area.

pix(length: float) → int[source]
Convert a distance [m] to pixels [px].

Parameters:
length – the input distance [m]

Returns:
the corresponding size [px]

pos2pix(x: float, y: float) → tuple[int, int][source]
Convert two world coordinates [m] into a position in the surface [px]

Parameters:
x – x world coordinate [m]

y – y world coordinate [m]

Returns:
the coordinates of the corresponding pixel [px]

vec2pix(vec: Tuple[float, float] | ndarray) → tuple[int, int][source]
Convert a world position [m] into a position in the surface [px].

Parameters:
vec – a world position [m]

Returns:
the coordinates of the corresponding pixel [px]

is_visible(vec: Tuple[float, float] | ndarray, margin: int = 50) → bool[source]
Is a position visible in the surface? :param vec: a position :param margin: margins around the frame to test for visibility :return: whether the position is visible

move_display_window_to(position: Tuple[float, float] | ndarray) → None[source]
Set the origin of the displayed area to center on a given world position.

Parameters:
position – a world position [m]

handle_event(event: Event) → None[source]
Handle pygame events for moving and zooming in the displayed area.

Parameters:
event – a pygame event

class highway_env.road.graphics.LaneGraphics[source]
A visualization of a lane.

STRIPE_SPACING: float = 4.33
Offset between stripes [m]

STRIPE_LENGTH: float = 3
Length of a stripe [m]

STRIPE_WIDTH: float = 0.3
Width of a stripe [m]

classmethod display(lane: AbstractLane, surface: WorldSurface) → None[source]
Display a lane on a surface.

Parameters:
lane – the lane to be displayed

surface – the pygame surface

classmethod striped_line(lane: AbstractLane, surface: WorldSurface, stripes_count: int, longitudinal: float, side: int) → None[source]
Draw a striped line on one side of a lane, on a surface.

Parameters:
lane – the lane

surface – the pygame surface

stripes_count – the number of stripes to draw

longitudinal – the longitudinal position of the first stripe [m]

side – which side of the road to draw [0:left, 1:right]

classmethod continuous_curve(lane: AbstractLane, surface: WorldSurface, stripes_count: int, longitudinal: float, side: int) → None[source]
Draw a striped line on one side of a lane, on a surface.

Parameters:
lane – the lane

surface – the pygame surface

stripes_count – the number of stripes to draw

longitudinal – the longitudinal position of the first stripe [m]

side – which side of the road to draw [0:left, 1:right]

classmethod continuous_line(lane: AbstractLane, surface: WorldSurface, stripes_count: int, longitudinal: float, side: int) → None[source]
Draw a continuous line on one side of a lane, on a surface.

Parameters:
lane – the lane

surface – the pygame surface

stripes_count – the number of stripes that would be drawn if the line was striped

longitudinal – the longitudinal position of the start of the line [m]

side – which side of the road to draw [0:left, 1:right]

classmethod draw_stripes(lane: AbstractLane, surface: WorldSurface, starts: list[float], ends: list[float], lats: list[float]) → None[source]
Draw a set of stripes along a lane.

Parameters:
lane – the lane

surface – the surface to draw on

starts – a list of starting longitudinal positions for each stripe [m]

ends – a list of ending longitudinal positions for each stripe [m]

lats – a list of lateral positions for each stripe [m]

class highway_env.road.graphics.RoadGraphics[source]
A visualization of a road lanes and vehicles.

static display(road: Road, surface: WorldSurface) → None[source]
Display the road lanes on a surface.

Parameters:
road – the road to be displayed

surface – the pygame surface

static display_traffic(road: Road, surface: WorldSurface, simulation_frequency: int = 15, offscreen: bool = False) → None[source]
Display the road vehicles on a surface.

Parameters:
road – the road to be displayed

surface – the pygame surface

simulation_frequency – simulation frequency

offscreen – render without displaying on a screen

static display_road_objects(road: Road, surface: WorldSurface, offscreen: bool = False) → None[source]
Display the road objects on a surface.

Parameters:
road – the road to be displayed

surface – the pygame surface

offscreen – whether the rendering should be done offscreen or not

class highway_env.road.graphics.RoadObjectGraphics[source]
A visualization of objects on the road.

classmethod display(object_: RoadObject, surface: WorldSurface, transparent: bool = False, offscreen: bool = False)[source]
Display a road objects on a pygame surface.

The objects is represented as a colored rotated rectangle

Parameters:
object – the vehicle to be drawn

surface – the surface to draw the object on

transparent – whether the object should be drawn slightly transparent

offscreen – whether the rendering should be done offscreen or not

static blit_rotate(surf: Surface, image: Surface, pos: ndarray | Sequence[float], angle: float, origin_pos: ndarray | Sequence[float] = None, show_rect: bool = False) → None[source]
Many thanks to https://stackoverflow.com/a/54714144.