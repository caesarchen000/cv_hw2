# ============================================================================
# File: config.py
# Date: 2026-03-27
# Author: TA
# Description: Experiment configurations.
# ============================================================================

################################################################
# NOTE:                                                        #
# You can modify these values to train with different settings #
# p.s. this file is only for training                          #
################################################################

# Experiment Settings
exp_name = 'default'  # name of experiment

# Model Options
model_type = 'mynet'  # 'mynet' or 'resnet18'

# Learning Options
epochs = 65                # a bit longer; final epochs often settle val acc
batch_size = 128            # batch size for dataloader 
use_adam = False           # Adam or SGD optimizer
lr = 1e-2                 # learning rate
milestones = [20, 40, 52]  # match epoch count; extra decays for a low-LR finish