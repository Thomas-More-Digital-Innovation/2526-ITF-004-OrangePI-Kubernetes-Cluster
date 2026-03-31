# Orange Pi 3 LTS - Armbian Setup

Armbian provides community support for the Orange Pi 3 LTS, though it is not an officially supported platform.

## Known Issue: Offline CPU Cores
The standard community images currently have a bug where only one CPU core is active, with the others remain offline.

**Diagnosis:**
You can verify the status of your CPU cores using the following command:
```bash
cat /sys/devices/system/cpu/cpu*/online
```

## Resolution
To resolve this performance issue, you must use a custom image that includes the necessary kernel fixes.

*   **Custom Image:** I am using a modified image based on a community [GitHub Pull Request](https://github.com/armbian/build/pull/9323#issuecomment-3900170092).
*   **Download:** The specific image used for this project can be found in the [project releases](https://github.com/Thomas-More-Digital-Innovation/2526-ITF-004-OrangePI-Kubernetes-Cluster/releases/tag/orangepi-image).
*   **Status:** While the official PR is still being refined, the custom image included in this repository works correctly with all cores enabled.

## Reference & Troubleshooting
*   [Armbian PR #9323](https://github.com/armbian/build/pull/9323) - Original discussion and fix attempt.
*   [DietPi Issue #7974](https://github.com/MichaIng/DietPi/issues/7974) - Similar issue reported on DietPi for the same hardware.