Armbian doesn't offially support Orange PI 3 LTS, but it is community supported instead.
However, the image doesn't work completely correct. Only one CPU core is online, the others are offline.
Core statuses can be checked with this command: `cat /sys/devices/system/cpu/cpu*/online`

I found a GitHub PR trying to fix the issue with cores being offline, but that PR didn't fix it yet. 
The user who submitted the PR has made a [custom image](https://github.com/armbian/build/pull/9323#issuecomment-3900170092) which is included in this repository.

Also I found an [issue at DietPi](https://github.com/MichaIng/DietPi/issues/7974) showing the same issue there.