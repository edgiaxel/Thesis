DQN  
[Deep Q Network (DQN)](https://arxiv.org/abs/1312.5602) builds on [Fitted Q-Iteration (FQI)](https://www.jmlr.org/papers/volume6/ernst05a/ernst05a.pdf) and make use of different tricks to stabilize the learning with neural networks: it uses a replay buffer, a target network and gradient clipping.  
Available Policies

| [MlpPolicy](https://stable-baselines3.readthedocs.io/en/master/modules/dqn.html#stable_baselines3.dqn.MlpPolicy) |  |
| :---- | :---- |
| [CnnPolicy](https://stable-baselines3.readthedocs.io/en/master/modules/dqn.html#stable_baselines3.dqn.CnnPolicy) | Policy class for DQN when using images as input. |
| [MultiInputPolicy](https://stable-baselines3.readthedocs.io/en/master/modules/dqn.html#stable_baselines3.dqn.MultiInputPolicy) | Policy class for DQN when using dict observations as input. |

Notes

* Original paper: [https\://arxiv.org/abs/1312.5602](https://arxiv.org/abs/1312.5602)  
* Further reference: [https\://www\.nature.com/articles/nature14236](https://www.nature.com/articles/nature14236)  
* Tutorial “From Tabular Q-Learning to DQN”: [https\://github.com/araffin/rlss23-dqn-tutorial](https://github.com/araffin/rlss23-dqn-tutorial)

Note  
This implementation provides only vanilla Deep Q-Learning and has no extensions such as Double-DQN, Dueling-DQN and Prioritized Experience Replay.  
Can I use?

* Recurrent policies: ❌  
* Multi processing: ✔️  
* Gym spaces:

| Space | Action | Observation |
| :---- | :---- | :---- |
| Discrete | ✔️ | ✔️ |
| Box | ❌ | ✔️ |
| MultiDiscrete | ❌ | ✔️ |
| MultiBinary | ❌ | ✔️ |
| Dict | ❌ | ✔️️ |

Example  
This example is only to demonstrate the use of the library and its functions, and the trained agents may not solve the environments. Optimized hyperparameters can be found in RL Zoo [repository](https://github.com/DLR-RM/rl-baselines3-zoo).  
import gymnasium as gym

from stable\_baselines3 import DQN

env \= gym.make("CartPole-v1", render\_mode="human")

model \= DQN("MlpPolicy", env, verbose=1)  
model.learn(total\_timesteps=10000, log\_interval=4)  
model.save("dqn\_cartpole")

del model \# remove to demonstrate saving and loading

model \= DQN.load("dqn\_cartpole")

obs, info \= env.reset()  
while True:  
    action, \_states \= model.predict(obs, deterministic=True)  
    obs, reward, terminated, truncated, info \= env.step(action)  
    if terminated or truncated:  
        obs, info \= env.reset()

Results  
Atari Games  
The complete learning curves are available in the [associated PR \#110](https://github.com/DLR-RM/stable-baselines3/pull/110).  
How to replicate the results?  
Clone the [rl-zoo repo](https://github.com/DLR-RM/rl-baselines3-zoo):  
git clone https\://github.com/DLR-RM/rl-baselines3-zoo  
cd rl-baselines3-zoo/

Run the benchmark (replace \$ENV\_ID by the env id, for instance BreakoutNoFrameskip-v4):  
python train.py \--algo dqn \--env \$ENV\_ID \--eval-episodes 10 \--eval-freq 10000

Plot the results:  
python scripts/all\_plots.py \-a dqn \-e Pong Breakout \-f logs/ \-o logs/dqn\_results  
python scripts/plot\_from\_file.py \-i logs/dqn\_results.pkl \-latex \-l DQN

## **First, the big picture**

Imagine we're training an agent to play a simple game. At every turn, it observes the current situation, chooses an action, receives a reward, and sees what happens next.

For example, in MountainCar, the agent sees the car's position and velocity and chooses whether to accelerate left, do nothing, or accelerate right.

The agent doesn't initially know which actions are good. It must learn from experience.

DQN, PPO, and A2C all learn from that experience, but they approach the problem differently.

Here is the most important distinction:

| Algorithm | What it primarily learns | Main learning mechanism |
| ----- | ----- | ----- |
| DQN | How valuable each available action is in a state | Learn action-value estimates and choose high-valued actions |
| PPO | A policy: the probability of choosing each action | Improve the policy using estimated advantages, with clipping to discourage excessively large updates |
| A2C | An actor policy and a critic's state-value estimate | Improve the actor using feedback from the critic |

A neural network is not the algorithm itself. It's a function approximator used to represent the knowledge that the algorithm learns.

For instance, a DQN network estimates action values. A PPO policy network estimates action probabilities. These networks may both use similar layers, but they learn different things.

# **1\. On-policy versus off-policy**

This distinction explains a lot of the differences between DQN and PPO/A2C.

## **1.1 What is a policy?**

A policy is a rule for choosing actions based on the current state.

We commonly write it as:

\\\[ \\pi(a\\mid s) \\\]

Read this as: the probability of taking action $a$, given state $s$. For a deterministic policy, the rule may simply select one action.

Imagine a car approaching the top of a hill. Its state includes its position and velocity.

A policy might choose:

* Accelerate left: 70% probability.  
* Do nothing: 5% probability.  
* Accelerate right: 25% probability.

Those probabilities describe a stochastic policy. A deterministic policy might always choose the action with the highest estimated value instead.

## **1.2 On-policy: learn from the policy you're currently using**

Imagine you're learning to play basketball.

You try a particular shooting technique, observe the results, and adjust that technique. After adjusting it, you practice using the updated technique and learn from the resulting attempts.

That's the basic intuition behind on-policy learning.

PPO and A2C collect experience using their current policy, then use that experience to update the policy. After updating, they collect new experience using the updated policy.

On-policy doesn't mean the algorithm can never reuse collected data. PPO, for example, typically performs several optimization epochs on a batch of experience collected from its previous policy. But it limits how aggressively that policy is changed, and the data is normally discarded for policy training after that update cycle.

A2C usually collects a batch of recent experience, performs an update, and then gathers more data with the updated policy.

## **1.3 Off-policy: learn from experience generated by a different policy**

Now imagine you're learning basketball by studying recordings of your previous attempts, old practice sessions, and even attempts made using different techniques.

You don't need every example to come from the exact technique you're currently using.

That's the intuition behind off-policy learning.

DQN can store transitions generated by older versions of its behavior policy and learn from them later. It also learns toward a greedy target policy: the policy that selects the action with the highest estimated Q-value.

Its experience may have been generated by a behavior policy that sometimes chooses random actions to explore.

This distinction is important:

* Behavior policy: how the agent actually chooses actions while gathering experience.  
* Target policy: the policy the learning algorithm is trying to evaluate or improve.

For DQN, the behavior policy might be epsilon-greedy, while its target is based on choosing the action with the highest estimated value.

## **1.4 Why does this matter?**

| Question | DQN | PPO | A2C |
| ----- | ----- | ----- | ----- |
| Can it learn from older experience? | Yes, through replay | Normally uses recent policy data for a limited update cycle | Normally uses recent policy data for an update |
| Is the training data generated by the current policy? | Not necessarily | Yes, when collected | Yes, when collected |
| Can it learn from a separate behavior policy? | Yes, in its standard off-policy formulation | Not in the same straightforward standard formulation | Not in the same straightforward standard formulation |
| Typical data strategy | Replay buffer and random minibatches | Collect a rollout, optimize, collect another | Collect a rollout, update, collect another |

Yuuko: “Think of off-policy learning as being more flexible about where its learning examples came from. On-policy learning ties the update more closely to the agent's recent behavior.”

Yuume (Me-chan): “So DQN can learn from its old mistakes instead of immediately throwing away every old experience. That's actually useful.”

Yuuko: “Correct. But being able to reuse old experience doesn't automatically make DQN better. Old data can also become less representative of the situations the current policy encounters.”

# **2\. How DQN remembers: the replay buffer**

This is one of DQN's most distinctive features.

## **2.1 What does DQN store?**

Whenever the agent interacts with the environment, it records a transition:

$({s}_{t},{a}_{t},{r}_{t},{s}_{t+1},{d}_{t})$

Each component means:

* ${s}_{t}$: the state before the action.  
* ${a}_{t}$: the action taken.  
* ${r}_{t}$: the reward received.  
* ${s}_{t+1}$: the next state.  
* ${d}_{t}$: whether the transition ended the episode.

Imagine the agent is playing MountainCar. Its replay buffer might contain records like these:

| State (simplified) | Action | Reward | Next state | Episode ended? |
| ----- | ----- | ----- | ----- | ----- |
| Position \= \-0.50, velocity \= 0.00 | Accelerate right | \-1 | Position \= \-0.49, velocity \= 0.01 | No |
| Position \= \-0.49, velocity \= 0.01 | Accelerate right | \-1 | Position \= \-0.47, velocity \= 0.02 | No |
| Position \= \-0.47, velocity \= 0.02 | Accelerate left | \-1 | Position \= \-0.46, velocity \= 0.01 | No |

These are illustrative transitions, not measured MountainCar results.

The replay buffer stores many such experiences. When it reaches its capacity, implementations typically overwrite older experiences.

## **2.2 Why not learn only from the latest transition?**

Suppose the agent takes 1,000 actions in a row. Consecutive states are usually related: the next state is a consequence of the previous state and action.

If DQN trained only on consecutive transitions, its updates would be based on highly correlated samples. That can make neural-network training unstable.

The replay buffer helps by sampling a random minibatch from stored experience.

For example, it might select transitions from steps 12, 490, 127, 835, and 64, instead of training exclusively on steps 12 through 16\.

This gives the network a more varied set of examples in each update.

It also lets DQN use one experience in multiple training updates, improving how much learning it can extract from each environment interaction.

The original DQN paper by Mnih and colleagues describes experience replay and a separate target network as two key mechanisms for stabilizing deep Q-learning.

Human-level control through deep reinforcementlearning.pdf

## **2.3 Does the replay buffer remember what worked?**

Not in the human sense.

The buffer stores raw experience. It doesn't automatically label an action as good or bad.

The learning algorithm calculates a target for each sampled transition, compares that target with the network's prediction, and updates the network.

Over time, the network learns patterns from the stored experiences.

A standard DQN replay buffer samples transitions uniformly at random. More advanced variants, such as prioritized experience replay, deliberately sample certain transitions more often, but that's an additional technique—not a requirement of basic DQN.

Yuuki (Kii-chan): “So the replay buffer is a memory box. The network is the thing that learns from the box. The box itself isn't intelligent.”

Yuuko: “Precisely.”

# **3\. How DQN estimates Q-values**

Now we get to the mathematical heart of DQN.

## **3.1 What is a Q-value?**

A Q-value estimates how much discounted future reward the agent can expect when it takes a particular action in a particular state.

We write it as:

$Q(s,a)$

Read that as: the value of taking action $a$ in state $s$.

Suppose a car is at the bottom of a hill. DQN estimates a Q-value for each possible action.

| Action | Estimated Q-value |
| ----- | ----- |
| Accelerate left | 12.0 |
| Do nothing | 8.5 |
| Accelerate right | 10.2 |

These values are purely illustrative. They aren't actual MountainCar values.

If the agent were choosing greedily, it would select accelerate left, because $12.0$ is the largest estimate.

But here's the important question: where did the Q-values come from?

The neural network starts with parameters that do not yet encode a useful strategy. DQN improves its predictions using rewards and the expected value of future states.

## **3.2 The Bellman idea: today's value depends on tomorrow's value**

The fundamental idea is:

> The value of an action is the reward received now, plus the discounted value of what can happen next.

The standard optimal action-value relationship is:

${Q}^{*}(s,a)=E\left[{r+\gamma \max\limits_{a'}{Q}^{*}(s',a')}\right]$

Let's decode it:

* ${Q}^{*}(s,a)$: the optimal Q-value for the current state and action.  
* $r$: the immediate reward.  
* $\gamma$: the discount factor.  
* $s'$: the next state.  
* $a'$: a possible action in the next state.  
* $\max\limits_{a'}$: choose the highest-valued next action.  
* $E$: account for possible outcomes and their probabilities.

In plain English:

A good action earns a good immediate reward, leads to promising future states, or both.

That's what lets an agent learn long-term strategies even when an action doesn't immediately pay off.

## **3.3 A complete numerical example**

Imagine an agent takes an action and receives:

* Immediate reward: $r=-1$.  
* Discount factor: $\gamma =0.9$.  
* Highest estimated Q-value in the next state: $Q(s',a')=10$.

For now, assume the transition is nonterminal.

The learning target is:

$y=r+\gamma \max\limits_{a'}Q(s',a')$

Substitute the numbers:

$y=-1+0.9(10)$  
\\\[ \\boxed{y=8} \\\]

The target is `8`.

Why? The agent receives `-1` now, but the next state is estimated to offer a future return of `10`. After discounting that future estimate, the combined target becomes `8`.

This doesn't mean the agent literally receives a reward of `8` from the environment. It means DQN is trying to make its estimate of the current action's value approach `8`.

## **3.4 How does the network learn from that target?**

Suppose the network currently predicts:

$Q(s,a)=5$

But the target is:

$y=8$

The network's prediction is too low by `3`.

The prediction error is:

$\delta =y-Q(s,a)$

$\delta =8-5=3$

DQN commonly minimizes a squared-error loss:

$L=(y-Q(s,a){)}^{2}$

For this example:

$L=(8-5{)}^{2}=9$

The loss is `9`. The neural network uses gradient-based optimization to adjust its parameters so that, over many updates, its Q-value predictions better match the targets.

It does not simply add `3` to the Q-value. Changing neural-network parameters can affect predictions for many different states and actions, so the update is more complicated.

A standard DQN implementation uses a separate target network to calculate the target. That makes the target more stable while the main network is being updated.

## **3.5 The full DQN target**

In standard DQN, the target is typically written:

\\\[ y= \\begin{cases} r, & \\text{if the transition is terminal}\\\\ r+\\gamma\\max\_{a'}Q\_{\\text{target}}(s',a'), & \\text{otherwise} \\end{cases} \\\]

For a terminal transition, the future-value term is removed because there is no continuation beyond the terminal state.

This is an important implementation detail. In Gymnasium, `terminated` and `truncated` are separate signals, and the appropriate treatment depends on the task and the algorithm's bootstrapping convention. A time-limit truncation is not always equivalent to a true terminal state.

The DQN paper's learning objective compares its current prediction against a target built from the immediate reward and the next state's highest estimated action value.

Playing Atari with Deep Reinforcement Learning.pdf

## **3.6 Why does DQN need a target network?**

Here's a potential problem.

The main network predicts Q-values, but those predictions also help determine the targets used to train that same network. If both sides change rapidly, learning can become unstable.

DQN reduces this problem by maintaining two networks:

* Online network: updated frequently through gradient descent.  
* Target network: copied from the online network periodically, or updated using another specified schedule.

The target network provides the future-value estimate in the learning target. Holding its parameters fixed for a while prevents the target from moving after every single update.

Think of it as solving a worksheet using a reference answer key that stays unchanged for a short period. You update your skills against that reference, then refresh the answer key later.

The target network is not a second independent agent. It is a more slowly updated copy used to stabilize learning.

## **3.7 How does DQN explore?**

If DQN always chooses the action with the highest current Q-value, it may never discover that another action is better.

A common solution is epsilon-greedy exploration:

* With probability $1-\epsilon$, choose the action with the highest Q-value.  
* With probability $\epsilon$, choose a random action.

Suppose $\epsilon =0.1$. The agent chooses randomly about 10% of the time and greedily about 90% of the time, assuming the standard epsilon-greedy rule.

Early in training, epsilon may be relatively high. It can then be reduced so the agent relies more heavily on its learned Q-values.

This introduces the exploration–exploitation trade-off:

* Exploration: try actions to discover what happens.  
* Exploitation: use what you've learned to choose promising actions.

Yuuna: “DQN doesn't know the right move at the beginning. It guesses, stores what happened, and keeps correcting its estimates.”

Yuuko: “And those estimates are learned predictions, not guaranteed truths. A Q-value of `12` doesn't mean the action will earn exactly 12 reward points. It means the network estimates a certain expected discounted return.”

PPO  
The [Proximal Policy Optimization](https://arxiv.org/abs/1707.06347) algorithm combines ideas from A2C (having multiple workers) and TRPO (it uses a trust region to improve the actor).  
The main idea is that after an update, the new policy should be not too far from the old policy. For that, ppo uses clipping to avoid too large update.  
Note  
PPO contains several modifications from the original algorithm not documented by OpenAI: advantages are normalized and value function can be also clipped.  
Notes

* Original paper: [https\://arxiv.org/abs/1707.06347](https://arxiv.org/abs/1707.06347)  
* Clear explanation of PPO on Arxiv Insights channel: [https\://www\.youtube.com/watch?v=5P7I-xPq8u8](https://www.youtube.com/watch?v=5P7I-xPq8u8)  
* OpenAI blog post: [https\://openai.com/research/openai-baselines-ppo](https://openai.com/research/openai-baselines-ppo)  
* Spinning Up guide: [https\://spinningup.openai.com/en/latest/algorithms/ppo.html](https://spinningup.openai.com/en/latest/algorithms/ppo.html)  
* 37 implementation details blog: [https\://iclr-blog-track.github.io/2022/03/25/ppo-implementation-details/](https://iclr-blog-track.github.io/2022/03/25/ppo-implementation-details/)

Can I use?  
Note  
A recurrent version of PPO is available in our contrib repo: [https\://sb3-contrib.readthedocs.io/en/master/modules/ppo\_recurrent.html](https://sb3-contrib.readthedocs.io/en/master/modules/ppo_recurrent.html)  
However we advise users to start with simple frame-stacking as a simpler, faster and usually competitive alternative, more info in our report: [https\://wandb.ai/sb3/no-vel-envs/reports/PPO-vs-RecurrentPPO-aka-PPO-LSTM-on-environments-with-masked-velocity–VmlldzoxOTI4NjE4](https://wandb.ai/sb3/no-vel-envs/reports/PPO-vs-RecurrentPPO-aka-PPO-LSTM-on-environments-with-masked-velocity--VmlldzoxOTI4NjE4) See also [Procgen paper appendix Fig 11\.](https://arxiv.org/abs/1912.01588). In practice, you can stack multiple observations using VecFrameStack.

* Recurrent policies: ❌  
* Multi processing: ✔️  
* Gym spaces:

| Space | Action | Observation |
| :---- | :---- | :---- |
| Discrete | ✔️ | ✔️ |
| Box | ✔️ | ✔️ |
| MultiDiscrete | ✔️ | ✔️ |
| MultiBinary | ✔️ | ✔️ |
| Dict | ❌ | ✔️ |

Example  
This example is only to demonstrate the use of the library and its functions, and the trained agents may not solve the environments. Optimized hyperparameters can be found in RL Zoo [repository](https://github.com/DLR-RM/rl-baselines3-zoo).  
Train a PPO agent on CartPole-v1 using 4 environments.  
import gymnasium as gym

from stable\_baselines3 import PPO  
from stable\_baselines3.common.env\_util import make\_vec\_env

\# Parallel environments  
vec\_env \= make\_vec\_env("CartPole-v1", n\_envs=4)

model \= PPO("MlpPolicy", vec\_env, verbose=1)  
model.learn(total\_timesteps=25000)  
model.save("ppo\_cartpole")

del model \# remove to demonstrate saving and loading

model \= PPO.load("ppo\_cartpole")

obs \= vec\_env.reset()  
while True:  
    action, \_states \= model.predict(obs)  
    obs, rewards, dones, info \= vec\_env.step(action)  
    vec\_env.render("human")

Note  
PPO is meant to be run primarily on the CPU, especially when you are not using a CNN. To improve CPU utilization, try turning off the GPU and using SubprocVecEnv instead of the default DummyVecEnv:  
from stable\_baselines3 import PPO  
from stable\_baselines3.common.env\_util import make\_vec\_env  
from stable\_baselines3.common.vec\_env import SubprocVecEnv

if \_\_name\_\_=="\_\_main\_\_":  
    env \= make\_vec\_env("CartPole-v1", n\_envs=8, vec\_env\_cls=SubprocVecEnv)  
    model \= PPO("MlpPolicy", env, device="cpu")  
    model.learn(total\_timesteps=25\_000)

For more information, see [Vectorized Environments](https://stable-baselines3.readthedocs.io/en/master/guide/vec_envs.html), [Issue \#1245](https://github.com/DLR-RM/stable-baselines3/issues/1245#issuecomment-1435766949) or the [Multiprocessing notebook](https://colab.research.google.com/github/Stable-Baselines-Team/rl-colab-notebooks/blob/sb3/multiprocessing_rl.ipynb).  
Note  
Using gSDE (Generalized State-Dependent Exploration) during inference (see [issue \#1767](https://github.com/DLR-RM/stable-baselines3/issues/1767)):  
When using PPO models trained with use\_sde=True, the automatic noise resetting that occurs during training (controlled by sde\_sample\_freq) does not happen when using model.predict() for inference. This results in deterministic behavior even when deterministic=False.  
For continuous control tasks, it is recommended to use deterministic behavior during inference (deterministic=True). If you need stochastic behavior during inference, you must manually reset the noise by calling model.policy.reset\_noise(env.num\_envs) at appropriate intervals based on your desired sde\_sample\_freq.  
Results  
Atari Games  
The complete learning curves are available in the [associated PR \#110](https://github.com/DLR-RM/stable-baselines3/pull/110).  
PyBullet Environments  
Results on the PyBullet benchmark (2M steps) using 6 seeds. The complete learning curves are available in the [associated issue \#48](https://github.com/DLR-RM/stable-baselines3/issues/48).  
Note  
Hyperparameters from the [gSDE paper](https://arxiv.org/abs/2005.05719) were used (as they are tuned for PyBullet envs).  
Gaussian means that the unstructured Gaussian noise is used for exploration, gSDE (generalized State-Dependent Exploration) is used otherwise.

| Environments | A2C | A2C | PPO | PPO |
| :---- | :---- | :---- | :---- | :---- |
|  | Gaussian | gSDE | Gaussian | gSDE |
| HalfCheetah | 2003 \+/- 54 | 2032 \+/- 122 | 1976 \+/- 479 | 2826 \+/- 45 |
| Ant | 2286 \+/- 72 | 2443 \+/- 89 | 2364 \+/- 120 | 2782 \+/- 76 |
| Hopper | 1627 \+/- 158 | 1561 \+/- 220 | 1567 \+/- 339 | 2512 \+/- 21 |
| Walker2D | 577 \+/- 65 | 839 \+/- 56 | 1230 \+/- 147 | 2019 \+/- 64 |

How to replicate the results?  
Clone the [rl-zoo repo](https://github.com/DLR-RM/rl-baselines3-zoo):  
git clone https\://github.com/DLR-RM/rl-baselines3-zoo  
cd rl-baselines3-zoo/

Run the benchmark (replace \$ENV\_ID by the envs mentioned above):  
python train.py \--algo ppo \--env \$ENV\_ID \--eval-episodes 10 \--eval-freq 10000

Plot the results (here for PyBullet envs only):  
python scripts/all\_plots.py \-a ppo \-e HalfCheetah Ant Hopper Walker2D \-f logs/ \-o logs/ppo\_results  
python scripts/plot\_from\_file.py \-i logs/ppo\_results.pkl \-latex \-l PPO

# **4\. How PPO works and why it uses clipping**

DQN asks, “How valuable is each action?”

PPO asks a different question:

“How should I change the probabilities of my actions to get better results, without changing my policy too drastically in one update?”

## **4.1 PPO learns a policy directly**

Suppose the agent has three possible actions.

Its policy network outputs probabilities:

| Action | Old policy probability |
| ----- | ----- |
| Accelerate left | 0.60 |
| Do nothing | 0.10 |
| Accelerate right | 0.30 |

The agent samples an action from this distribution. For example, it might choose accelerate left.

After collecting experience and evaluating how useful its actions were, PPO updates the policy network.

The probabilities might become:

| Action | New policy probability |
| ----- | ----- |
| Accelerate left | 0.70 |
| Do nothing | 0.08 |
| Accelerate right | 0.22 |

These values are illustrative.

The policy has changed, increasing the probability of accelerating left and reducing the probability of the other actions. But PPO's update mechanism is designed to discourage overly aggressive changes.

Notice that the probabilities still add up to 1\. The policy is a probability distribution over the available actions.

For continuous actions, PPO commonly uses a probability distribution over continuous values instead. The principle is the same, but the network's outputs and probability calculations differ.

## **4.2 How does PPO know which action was good?**

This is where the advantage estimate enters.

An advantage estimates whether an action performed better or worse than expected for the state in which it was taken.

We write it as:

$A(s,a)=Q(s,a)-V(s)$

Here:

* $Q(s,a)$ estimates the return after taking action $a$ in state $s$.  
* $V(s)$ estimates the return from state $s$, averaged according to the policy.  
* $A(s,a)$ compares the action's estimated return with that baseline.

Imagine the critic estimates that the current state is worth `5`.

Then we compare two actions:

| Action | Estimated Q-value | State-value estimate | Advantage |
| ----- | ----- | ----- | ----- |
| A | 8 | 5 | \+3 |
| B | 2 | 5 | \-3 |

For Action A:

$A(s,A)=8-5=3$

It performed better than the state-value baseline predicts.

For Action B:

$A(s,B)=2-5=-3$

It performed worse than the baseline predicts.

The intuition is straightforward:

* Positive advantage: increase the probability of the action, all else equal.  
* Negative advantage: decrease the probability of the action, all else equal.

This is the central idea of policy-gradient learning.

The word advantage doesn't mean an action is absolutely good or bad. It measures how it compares with the baseline. An action with a negative advantage can still have a positive expected return; it may simply be worse than the alternatives available in that state.

## **4.3 Before clipping: how does PPO measure a policy change?**

Suppose an action had probability `0.50` under the old policy.

After a proposed update, its probability becomes `0.60`.

PPO calculates a probability ratio:

\\\[ r\_t(\\theta)= \\frac{\\pi\_{\\theta}(a\_t\\mid s\_t)} {\\pi\_{\\theta\_{\\text{old}}}(a\_t\\mid s\_t)} \\\]

The symbols mean:

* \\(\\pi\_{\\theta}(a\_t\\mid s\_t)\\): probability of the action under the new policy.  
* \\(\\pi\_{\\theta\_{\\text{old}}}(a\_t\\mid s\_t)\\): probability of that same action under the old policy.  
* ${r}_{t}(\theta )$: the ratio between those probabilities.

Using our example:

${r}_{t}=\frac{0.60}{0.50}=1.2$

The ratio is `1.2`, meaning the action is now 1.2 times as likely under the new policy as it was under the old one.

Other examples:

| Old probability | New probability | Ratio | Meaning |
| ----- | ----- | ----- | ----- |
| 0.50 | 0.60 | 1.20 | 20% relative increase |
| 0.50 | 0.40 | 0.80 | 20% relative decrease |
| 0.20 | 0.40 | 2.00 | Twice as likely |
| 0.60 | 0.30 | 0.50 | Half as likely |

These are ratios, not percentage-point differences. Moving from `0.50` to `0.60` is an increase of 10 percentage points, but a relative increase of 20%.

## **4.4 Why can a large update be dangerous?**

Suppose the agent tries an action once and receives a very favorable outcome.

Without a safeguard, the update might increase that action's probability dramatically based on limited experience. The agent could then overcommit to that behavior before gathering enough evidence.

The reverse can happen too: a temporarily bad outcome can cause an action's probability to collapse too quickly.

PPO's clipping objective is designed to limit the incentive for excessively large probability-ratio changes within its policy update.

The original PPO paper introduces the clipped surrogate objective specifically to make multiple optimization epochs on collected data more practical while discouraging destructive policy updates.

Proximal Policy Optimization Algorithms.pdf

## **4.5 The clipping equation**

The central PPO objective is:

\\\[ L^{\\text{CLIP}}(\\theta)= \\mathbb{E}\_t \\left\[ \\min\\left( r\_t(\\theta)\\hat A\_t,\\, \\operatorname{clip} (r\_t(\\theta),1-\\epsilon,1+\\epsilon)\\hat A\_t \\right) \\right\] \\\]

That looks intimidating. Let's decode it one piece at a time.

* ${r}_{t}(\theta )$: how the new action probability compares with the old probability.  
* ${\hat{A}}_{t}$: the estimated advantage of the action.  
* $\epsilon$: the clipping range, often illustrated with `0.2`.  
* \\(\\operatorname{clip}(\\cdot)\\): restricts the ratio to a specified interval.  
* $\min\limits_{}(\cdot ,\cdot )$: takes the less favorable of the two objective terms.  
* ${E}_{t}$: averages the objective over collected training samples.

If $\epsilon =0.2$, the ratio is clipped to:

$[1-0.2,1+0.2]=[0.8,1.2]$

The range is `0.8` to `1.2`.

Important: clipping does not directly force every action probability to remain within 20% of its old probability. It clips the ratio used in the objective, and the `min` operation makes the objective stop rewarding certain additional changes beyond the range. Other parts of the training process can still affect the final policy.

Let's calculate the objective for two cases.

### **Case A: an action has a positive advantage**

Suppose:

$\hat{A}=2,r=1.5,\epsilon =0.2$

The unclipped term is:

$r\hat{A}=1.5(2)=3$

The clipped ratio is:

\\\[ \\operatorname{clip}(1.5,0.8,1.2)=1.2 \\\]

The clipped term is:

$1.2(2)=2.4$

PPO takes the minimum:

$\min\limits_{}(3,2.4)=2.4$

Without clipping, this sample's objective would be `3`. With clipping, it is `2.4`.

Why? The action already has a positive advantage, and the policy has increased its probability substantially. PPO removes the extra incentive to keep pushing that increase beyond the clipping range.

### **Case B: an action has a negative advantage**

Now suppose:

$\hat{A}=-2,r=0.5,\epsilon =0.2$

The unclipped term is:

$0.5(-2)=-1$

The clipped ratio is:

\\\[ \\operatorname{clip}(0.5,0.8,1.2)=0.8 \\\]

The clipped term is:

$0.8(-2)=-1.6$

The objective becomes:

$\min\limits_{}(-1,-1.6)=-1.6$

Again, clipping removes the additional incentive to keep changing the probability in the direction that would make the objective look better beyond the clipping range.

These calculations illustrate the core idea. The actual PPO objective averages many samples, and the optimizer updates the neural-network parameters using gradients from that objective.

## **4.6 What does PPO actually do during training?**

A typical PPO iteration follows this process:

1. Run the current policy in the environment to collect a batch of transitions.  
2. Estimate returns and advantages for those transitions.  
3. Calculate the old policy probabilities for the actions that were taken.  
4. Optimize the policy using the clipped objective over several minibatches and epochs.  
5. Train the value function using a value-prediction loss.  
6. Begin another collection phase using the updated policy.

PPO commonly includes an entropy bonus to encourage exploration and a value-function loss to train its critic. The exact implementation and loss coefficients depend on the configuration.

The crucial point is that PPO doesn't simply clip the neural-network weights. It clips the probability ratio inside its learning objective.

Yuuko: “Clipping is a safeguard on the incentive to make a policy change. It is not a hard guarantee that the complete policy can never move more than 20%.”

Yuume: “So it doesn't put a physical limiter on the whole neural network. It changes the objective the optimizer is trying to maximize.”

Yuuko: “Exactly.”

A2C  
A synchronous, deterministic variant of [Asynchronous Advantage Actor Critic (A3C)](https://arxiv.org/abs/1602.01783). It uses multiple workers to avoid the use of a replay buffer.  
Warning  
If you find training unstable or want to match performance of stable-baselines A2C, consider using RMSpropTFLike optimizer from stable\_baselines3.common.sb2\_compat.rmsprop\_tf\_like. You can change optimizer with A2C(policy\_kwargs=dict(optimizer\_class=RMSpropTFLike, optimizer\_kwargs=dict(eps=1e-5))). Read more [here](https://github.com/DLR-RM/stable-baselines3/pull/110#issuecomment-663255241).  
Notes

* Original paper: [https\://arxiv.org/abs/1602.01783](https://arxiv.org/abs/1602.01783)  
* OpenAI blog post: [https\://openai.com/index/openai-baselines-acktr-a2c/](https://openai.com/index/openai-baselines-acktr-a2c/)

Can I use?

* Recurrent policies: ❌  
* Multi processing: ✔️  
* Gym spaces:

| Space | Action | Observation |
| :---- | :---- | :---- |
| Discrete | ✔️ | ✔️ |
| Box | ✔️ | ✔️ |
| MultiDiscrete | ✔️ | ✔️ |
| MultiBinary | ✔️ | ✔️ |
| Dict | ❌ | ✔️ |

Example  
This example is only to demonstrate the use of the library and its functions, and the trained agents may not solve the environments. Optimized hyperparameters can be found in RL Zoo [repository](https://github.com/DLR-RM/rl-baselines3-zoo).  
Train a A2C agent on CartPole-v1 using 4 environments.  
from stable\_baselines3 import A2C  
from stable\_baselines3.common.env\_util import make\_vec\_env

\# Parallel environments  
vec\_env \= make\_vec\_env("CartPole-v1", n\_envs=4)

model \= A2C("MlpPolicy", vec\_env, verbose=1)  
model.learn(total\_timesteps=25000)  
model.save("a2c\_cartpole")

del model \# remove to demonstrate saving and loading

model \= A2C.load("a2c\_cartpole")

obs \= vec\_env.reset()  
while True:  
    action, \_states \= model.predict(obs)  
    obs, rewards, dones, info \= vec\_env.step(action)  
    vec\_env.render("human")

Note  
A2C is meant to be run primarily on the CPU, especially when you are not using a CNN. To improve CPU utilization, try turning off the GPU and using SubprocVecEnv instead of the default DummyVecEnv:  
from stable\_baselines3 import A2C  
from stable\_baselines3.common.env\_util import make\_vec\_env  
from stable\_baselines3.common.vec\_env import SubprocVecEnv

if \_\_name\_\_=="\_\_main\_\_":  
    env \= make\_vec\_env("CartPole-v1", n\_envs=8, vec\_env\_cls=SubprocVecEnv)  
    model \= A2C("MlpPolicy", env, device="cpu")  
    model.learn(total\_timesteps=25\_000)

For more information, see [Vectorized Environments](https://stable-baselines3.readthedocs.io/en/master/guide/vec_envs.html), [Issue \#1245](https://github.com/DLR-RM/stable-baselines3/issues/1245) or the [Multiprocessing notebook](https://colab.research.google.com/github/Stable-Baselines-Team/rl-colab-notebooks/blob/sb3/multiprocessing_rl.ipynb).  
Note  
Using gSDE (Generalized State-Dependent Exploration) during inference (see [issue \#1767](https://github.com/DLR-RM/stable-baselines3/issues/1767)):  
When using A2C models trained with use\_sde=True, the automatic noise resetting that occurs during training (controlled by sde\_sample\_freq) does not happen when using model.predict() for inference. This results in deterministic behavior even when deterministic=False.  
For continuous control tasks, it is recommended to use deterministic behavior during inference (deterministic=True). If you need stochastic behavior during inference, you must manually reset the noise by calling model.policy.reset\_noise(env.num\_envs) at appropriate intervals based on your desired sde\_sample\_freq.  
Results  
Atari Games  
The complete learning curves are available in the [associated PR \#110](https://github.com/DLR-RM/stable-baselines3/pull/110).  
PyBullet Environments  
Results on the PyBullet benchmark (2M steps) using 6 seeds. The complete learning curves are available in the [associated issue \#48](https://github.com/DLR-RM/stable-baselines3/issues/48).  
Note  
Hyperparameters from the [gSDE paper](https://arxiv.org/abs/2005.05719) were used (as they are tuned for PyBullet envs).  
Gaussian means that the unstructured Gaussian noise is used for exploration, gSDE (generalized State-Dependent Exploration) is used otherwise.

| Environments | A2C | A2C | PPO | PPO |
| :---- | :---- | :---- | :---- | :---- |
|  | Gaussian | gSDE | Gaussian | gSDE |
| HalfCheetah | 2003 \+/- 54 | 2032 \+/- 122 | 1976 \+/- 479 | 2826 \+/- 45 |
| Ant | 2286 \+/- 72 | 2443 \+/- 89 | 2364 \+/- 120 | 2782 \+/- 76 |
| Hopper | 1627 \+/- 158 | 1561 \+/- 220 | 1567 \+/- 339 | 2512 \+/- 21 |
| Walker2D | 577 \+/- 65 | 839 \+/- 56 | 1230 \+/- 147 | 2019 \+/- 64 |

How to replicate the results?  
Clone the [rl-zoo repo](https://github.com/DLR-RM/rl-baselines3-zoo):  
git clone https\://github.com/DLR-RM/rl-baselines3-zoo  
cd rl-baselines3-zoo/

Run the benchmark (replace \$ENV\_ID by the envs mentioned above):  
python train.py \--algo a2c \--env \$ENV\_ID \--eval-episodes 10 \--eval-freq 10000

Plot the results (here for PyBullet envs only):  
python scripts/all\_plots.py \-a a2c \-e HalfCheetah Ant Hopper Walker2D \-f logs/ \-o logs/a2c\_results  
python scripts/plot\_from\_file.py \-i logs/a2c\_results.pkl \-latex \-l A2C

# **5\. How the actor and critic work together in A2C**

A2C stands for Advantage Actor-Critic.

Unlike DQN, which primarily learns action values, A2C separates its responsibilities into two cooperating components:

* Actor: chooses actions.  
* Critic: evaluates states to help the actor learn.

Let's imagine you're learning to drive.

The actor is the driver making decisions: steer left, accelerate, or brake.

The critic is like a coach evaluating the situation and giving feedback: “That maneuver was better than expected,” or “That decision made things worse.”

The coach doesn't directly take control of the car. The coach provides information that helps the driver improve.

## **5.1 What does the actor learn?**

The actor learns a policy:

\\\[ \\pi\_\\theta(a\\mid s) \\\]

It outputs the probability of choosing each available action for the current state.

For example:

| Action | Actor's probability |
| ----- | ----- |
| Accelerate left | 0.20 |
| Do nothing | 0.10 |
| Accelerate right | 0.70 |

The actor samples an action from this distribution, or selects actions according to the implementation's sampling or evaluation rule.

During training, the actor's parameters are updated so that actions with positive estimated advantages become more likely and actions with negative estimated advantages become less likely, on average.

## **5.2 What does the critic learn?**

The critic typically learns a state-value function:

${V}_{\phi }(s)$

Here, $\phi$ represents the critic's network parameters.

Unlike DQN's $Q(s,a)$, which estimates the value of a particular state-action pair, the critic's $V(s)$ estimates the expected return from a state when following the current policy.

Suppose the critic predicts:

$V(s)=5$

This means the critic estimates an expected discounted return of `5` from that state under the policy being evaluated. It doesn't mean the agent will definitely receive exactly 5 reward.

The critic learns by comparing its value predictions with targets constructed from observed rewards and estimates of future value.

For a simple one-step target:

${y}_{t}={r}_{t}+\gamma V({s}_{t+1})$

If the agent receives `-1`, gamma is `0.9`, and the critic estimates the next state as worth `10`, then:

${y}_{t}=-1+0.9(10)=8$

The critic's target is `8`, so it adjusts its prediction of the current state toward that target.

For a terminal transition, the future-value term is normally omitted.

In practice, A2C can use multi-step returns rather than only one-step targets. That lets it incorporate several observed rewards before bootstrapping from the critic's estimate.

## **5.3 How does the critic help the actor?**

Let's put the pieces together.

Suppose:

* The critic estimates $V(s)=5$.  
* The agent takes Action A.  
* The estimated action return is $Q(s,A)=8$.

The advantage is:

$A(s,A)=Q(s,A)-V(s)$

$A(s,A)=8-5=3$

The positive advantage tells the actor that Action A performed better than expected from that state.

Now suppose Action B has an estimated return of `2`:

$A(s,B)=2-5=-3$

Action B performed worse than the baseline.

The actor uses those advantage estimates to adjust its policy. The critic provides the baseline and learns to predict future return; the actor learns which actions to favor.

This is why A2C is called actor-critic: both components are involved in learning, but they have different responsibilities.

## **5.4 How does the actor update mathematically?**

A common policy-gradient expression is:

\\\[ \\nabla\_\\theta J(\\theta) \\approx \\mathbb{E}\_t \\left\[ \\nabla\_\\theta\\log\\pi\_\\theta(a\_t\\mid s\_t)\\hat A\_t \\right\] \\\]

Let's translate it.

* $J(\theta )$: the objective we want to improve.  
* ${\nabla }_{\theta }$: the gradient with respect to the actor's parameters.  
* \\(\\log\\pi\_\\theta(a\_t\\mid s\_t)\\): the log-probability assigned to the action that was actually taken.  
* ${\hat{A}}_{t}$: the estimated advantage.  
* ${E}_{t}$: average over collected samples.

You do not need to derive the policy-gradient theorem from scratch to understand how the algorithm works. The practical interpretation is enough for now:

* If the advantage is positive, the gradient update tends to increase the probability of the sampled action.  
* If the advantage is negative, it tends to decrease that probability.  
* The neural network's shared parameters mean the update can also affect probabilities in other states.

The actor is not simply told “Action A gets 3 points.” Instead, the gradient tells the optimizer how to adjust the policy parameters based on the log-probability of the action and its estimated advantage.

## **5.5 Why doesn't A2C need PPO's clipping?**

A2C uses a policy-gradient objective, but standard A2C does not use PPO's clipped probability-ratio objective.

It can update the actor directly using its advantage-weighted policy gradient. Its learning behavior depends on factors such as the learning rate, the quality of the advantage estimates, and the amount of experience collected per update.

That can make its updates more sensitive to configuration choices or noisy estimates. PPO was designed partly to make repeated optimization on collected policy data more robust by using its clipped surrogate objective.

However, this doesn't mean A2C is inherently unstable or that PPO always performs better. Both can work well, and their relative performance depends on the environment, implementation, hyperparameters, and training budget.

The original PPO paper describes A2C as the synchronous counterpart to A3C and includes it among the policy-gradient methods used for comparison.

Proximal Policy Optimization Algorithms.pdf

## **5.6 What does A2C training look like?**

A typical A2C training cycle is:

1. The actor chooses actions in the environment.  
2. The agent collects states, actions, rewards, and next states.  
3. The critic estimates the values of states.  
4. The algorithm computes returns and advantages from the rewards and critic estimates.  
5. The critic updates its value predictions.  
6. The actor updates its policy using the advantages.  
7. The updated actor collects more experience.

In synchronous A2C, the algorithm can gather experience from multiple environment instances, aggregate the results, and perform a shared update. This is different from the asynchronous workers in the original A3C approach.

The actor and critic can use separate networks or share some network layers. The details depend on the implementation.

