## Hyperparameter Tuning

[https\://stable-baselines3.readthedocs.io/en/master/index.html](https://stable-baselines3.readthedocs.io/en/master/index.html)  
StableBaseline 3 default  
stable\_baselines3.dqn.DQN(policy, env, learning\_rate=0.0001, buffer\_size=1000000, learning\_starts=50000, batch\_size=32, tau=1.0, gamma=0.99, train\_freq=4, gradient\_steps=1, replay\_buffer\_class=None, replay\_buffer\_kwargs=None, optimize\_memory\_usage=False, target\_update\_interval=10000, exploration\_fraction=0.1, exploration\_initial\_eps=1.0, exploration\_final\_eps=0.05, max\_grad\_norm=10, stats\_window\_size=100, tensorboard\_log=None, policy\_kwargs=None, verbose=0, seed=None, device='auto', \_init\_setup\_model=True)

classstable\_baselines3.ppo.PPO(policy, env, learning\_rate=0.0003, n\_steps=2048, batch\_size=64, n\_epochs=10, gamma=0.99, gae\_lambda=0.95, clip\_range=0.2, clip\_range\_vf=None, normalize\_advantage=True, ent\_coef=0.0, vf\_coef=0.5, max\_grad\_norm=0.5, use\_sde=False, sde\_sample\_freq=-1, rollout\_buffer\_class=None, rollout\_buffer\_kwargs=None, target\_kl=None, stats\_window\_size=100, tensorboard\_log=None, policy\_kwargs=None, verbose=0, seed=None, device='auto', \_init\_setup\_model=True)

classstable\_baselines3.a2c.A2C(policy, env, learning\_rate=0.0007, n\_steps=5, gamma=0.99, gae\_lambda=1.0, ent\_coef=0.0, vf\_coef=0.5, max\_grad\_norm=0.5, rms\_prop\_eps=1e-05, use\_rms\_prop=True, use\_sde=False, sde\_sample\_freq=-1, rollout\_buffer\_class=None, rollout\_buffer\_kwargs=None, normalize\_advantage=False, stats\_window\_size=100, tensorboard\_log=None, policy\_kwargs=None, verbose=0, seed=None, device='auto', \_init\_setup\_model=True)

[https\://rl-baselines3-zoo.readthedocs.io/en/v2.5.0/guide/tuning.html\#id1](https://rl-baselines3-zoo.readthedocs.io/en/v2.5.0/guide/tuning.html#id1)  
Hyperparameter Tuning  
Hyperparameter Tuning  
We use Optuna for optimizing the hyperparameters. Not all hyperparameters are tuned, and tuning enforces certain default hyperparameter settings that may be different from the official defaults. See rl\_zoo3/hyperparams\_opt.py for the current settings for each agent.

Hyperparameters not specified in rl\_zoo3/hyperparams\_opt.py are taken from the associated YAML file and fallback to the default values of SB3 if not present.

Note: when using SuccessiveHalvingPruner (“halving”), you must specify \--n-jobs \> 1

Budget of 1000 trials with a maximum of 50000 steps:

python train.py \--algo ppo \--env MountainCar-v0 \-n 50000 \-optimize \--n-trials 1000 \--n-jobs 2 \\  
  \--sampler tpe \--pruner median  
Distributed optimization using a shared database is also possible (see the corresponding Optuna documentation):

python train.py \--algo ppo \--env MountainCar-v0 \-optimize \--study-name test \--storage sqlite:///example.db  
Print and save best hyperparameters of an Optuna study:

python scripts/parse\_study.py \-i path/to/study.pkl \--print-n-best-trials 10 \--save-n-best-hyperparameters 10  
The default budget for hyperparameter tuning is 500 trials and there is one intermediate evaluation for pruning/early stopping per 100k time steps.

Hyperparameters search space  
Note that the default hyperparameters used in the zoo when tuning are not always the same as the defaults provided in stable-baselines3. Consult the latest source code to be sure of these settings. For example:

PPO tuning assumes a network architecture with ortho\_init \= False when tuning, though it is True by default. You can change that by updating rl\_zoo3/hyperparams\_opt.py.

Non-episodic rollout in TD3 and DDPG assumes gradient\_steps \= train\_freq and so tunes only train\_freq to reduce the search space.

When working with continuous actions, we recommend to enable gSDE by uncommenting lines in rl\_zoo3/hyperparams\_opt.py.

## Optuna

Installation  
Optuna supports Python 3.9 or newer.

We recommend to install Optuna via pip:

\$ pip install optuna  
You can also install the development version of Optuna from master branch of Git repository:

\$ pip install git+https\://github.com/optuna/optuna.git  
You can also install Optuna via conda:

\$ conda install \-c conda-forge optuna  
© Copyright 2018, Optuna Contributors.

Built with Sphinx using a theme provided by Read the Docs. Privacy Policy.

Optuna: A hyperparameter optimization framework  
Optuna is an automatic hyperparameter optimization software framework, particularly designed for machine learning. It features an imperative, define-by-run style user API. Thanks to our define-by-run API, the code written with Optuna enjoys high modularity, and the user of Optuna can dynamically construct the search spaces for the hyperparameters.

Key Features  
Optuna has modern functionalities as follows:

Lightweight, versatile, and platform agnostic architecture

Handle a wide variety of tasks with a simple installation that has few requirements.

Pythonic search spaces

Define search spaces using familiar Python syntax including conditionals and loops.

Efficient optimization algorithms

Adopt state-of-the-art algorithms for sampling hyperparameters and efficiently pruning unpromising trials.

Easy parallelization

Scale studies to tens or hundreds of workers with little or no changes to the code.

Quick visualization

Inspect optimization histories from a variety of plotting functions.

Basic Concepts  
We use the terms study and trial as follows:

Study: optimization based on an objective function

Trial: a single execution of the objective function

Please refer to sample code below. The goal of a study is to find out the optimal set of hyperparameter values (e.g., classifier and svm\_c) through multiple trials (e.g., n\_trials=100). Optuna is a framework designed for the automation and the acceleration of the optimization studies.

Open in Colab

import ...

\# Define an objective function to be minimized.  
def objective(trial):

    \# Invoke suggest methods of a Trial object to generate hyperparameters.  
    regressor\_name \= trial.suggest\_categorical('classifier', \['SVR', 'RandomForest'\])  
    if regressor\_name \== 'SVR':  
        svr\_c \= trial.suggest\_float('svr\_c', 1e-10, 1e10, log=True)  
        regressor\_obj \= sklearn.svm.SVR(C=svr\_c)  
    else:  
        rf\_max\_depth \= trial.suggest\_int('rf\_max\_depth', 2, 32\)  
        regressor\_obj \= sklearn.ensemble.RandomForestRegressor(max\_depth=rf\_max\_depth)

    X, y \= sklearn.datasets.fetch\_california\_housing(return\_X\_y=True)  
    X\_train, X\_val, y\_train, y\_val \= sklearn.model\_selection.train\_test\_split(X, y, random\_state=0)

    regressor\_obj.fit(X\_train, y\_train)  
    y\_pred \= regressor\_obj.predict(X\_val)

    error \= sklearn.metrics.mean\_squared\_error(y\_val, y\_pred)

    return error  \# An objective value linked with the Trial object.

study \= optuna.create\_study()  \# Create a new study.  
study.optimize(objective, n\_trials=100)  \# Invoke optimization of the objective function.  
Web Dashboard  
Optuna Dashboard is a real-time web dashboard for Optuna. You can check the optimization history, hyperparameter importance, etc. in graphs and tables. You don’t need to create a Python script to call Optuna’s visualization functions. Feature requests and bug reports are welcome\!

https\://user-images.githubusercontent.com/5564044/204975098-95c2cb8c-0fb5-4388-abc4-da32f56cb4e5.gif  
optuna-dashboard can be installed via pip:

pip install optuna-dashboard  
Tip

Please check out the getting started section of Optuna Dashboard’s official documentation.

OptunaHub  
OptunaHub is a feature-sharing platform for Optuna. You can use the registered features and publish your packages. For more details, please refer to the official documentation.

\_images/optunahub-introduction.png  
optunahub can be installed via pip:

pip install optunahub  
Communication  
GitHub Discussions for questions.

GitHub Issues for bug reports and feature requests.

Contribution  
Any contributions to Optuna are welcome\! When you send a pull request, please follow the contribution guide.

