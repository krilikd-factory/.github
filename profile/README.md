<p align="center">
<a href="https://github.com/krilikd-factory"><img src="https://raw.githubusercontent.com/krilikd-factory/AutoSystemBoost/main/docs/assets/brand/links/factory_top.svg" alt="KRILIKD FACTORY: root tools for OnePlus that work as one system" width="100%" align="top"></a>
<a href="https://github.com/krilikd-factory"><img src="https://raw.githubusercontent.com/krilikd-factory/AutoSystemBoost/main/docs/assets/brand/links/factory_l.svg" alt="KRILIKD FACTORY" width="36.719%" align="top"></a><a href="https://github.com/krilikd-factory/KRILIKD-KERNEL"><img src="https://raw.githubusercontent.com/krilikd-factory/AutoSystemBoost/main/docs/assets/brand/links/factory_kernel.svg" alt="KRILIKD Kernel" width="19.766%" align="top"></a><a href="https://github.com/krilikd-factory/KriZygisk"><img src="https://raw.githubusercontent.com/krilikd-factory/AutoSystemBoost/main/docs/assets/brand/links/factory_kz.svg" alt="KriZygisk" width="21.094%" align="top"></a><a href="https://github.com/krilikd-factory/AutoSystemBoost"><img src="https://raw.githubusercontent.com/krilikd-factory/AutoSystemBoost/main/docs/assets/brand/links/factory_asb.svg" alt="AutoSystemBoost" width="22.422%" align="top"></a>
<a href="https://github.com/krilikd-factory"><img src="https://raw.githubusercontent.com/krilikd-factory/AutoSystemBoost/main/docs/assets/brand/links/factory_foot.svg" alt="KRILIKD FACTORY" width="100%" align="top"></a>
</p>

<p align="center">
  <a href="https://t.me/KRILIKD"><img src="https://img.shields.io/badge/Telegram-KRILIKD%20FACTORY-229ED9?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram"></a>
  <a href="https://github.com/krilikd-factory/AutoSystemBoost/stargazers"><img src="https://img.shields.io/github/stars/krilikd-factory/AutoSystemBoost?style=for-the-badge&logo=github&label=ASB%20stars&color=16a34a" alt="ASB stars"></a>
  <a href="https://github.com/krilikd-factory/AutoSystemBoost/releases"><img src="https://img.shields.io/github/downloads/krilikd-factory/AutoSystemBoost/total?style=for-the-badge&logo=github&label=ASB%20downloads&color=0f766e" alt="ASB downloads"></a>
</p>

---

<table>
<tr>
<td width="33%" valign="top" align="center">
<a href="https://github.com/krilikd-factory/KRILIKD-KERNEL"><img src="https://raw.githubusercontent.com/krilikd-factory/AutoSystemBoost/main/docs/assets/brand/icon_kernel.png" alt="KRILIKD Kernel" width="96"></a>
<h3><a href="https://github.com/krilikd-factory/KRILIKD-KERNEL">KRILIKD Kernel</a></h3>
<sub>⚡ GKI kernels for OnePlus: KernelSU-Next, SUSFS, NoMount, VPN Hide, BORE + ADIOS, Re-Kernel, calmer sleep and the exec gate for KriZygisk. Pinned, reproducible CI builds with a boot-safety check.</sub><br><br>
<a href="https://github.com/krilikd-factory/KRILIKD-KERNEL/releases/latest"><img src="https://img.shields.io/github/v/release/krilikd-factory/KRILIKD-KERNEL?style=flat-square&label=release&color=16a34a" alt="release"></a>
</td>
<td width="33%" valign="top" align="center">
<a href="https://github.com/krilikd-factory/KriZygisk"><img src="https://raw.githubusercontent.com/krilikd-factory/AutoSystemBoost/main/docs/assets/brand/icon_krizygisk.png" alt="KriZygisk" width="96"></a>
<h3><a href="https://github.com/krilikd-factory/KriZygisk">KriZygisk</a></h3>
<sub>🧬 One Zygisk for both module APIs on every root manager: hiding of its own traces, crash protection, boot-loop guard, root settings applied at once, the KRILIKD exec gate, ≈690 KB installed.</sub><br><br>
<a href="https://github.com/krilikd-factory/KriZygisk/releases/latest"><img src="https://img.shields.io/github/v/release/krilikd-factory/KriZygisk?style=flat-square&label=release&color=16a34a" alt="release"></a>
</td>
<td width="33%" valign="top" align="center">
<a href="https://github.com/krilikd-factory/AutoSystemBoost"><img src="https://raw.githubusercontent.com/krilikd-factory/AutoSystemBoost/main/docs/assets/brand/icon_asb.png" alt="AutoSystemBoost" width="96"></a>
<h3><a href="https://github.com/krilikd-factory/AutoSystemBoost">AutoSystemBoost</a></h3>
<sub>🛸 Adaptive tuning module: Smart mode that learns your day, native governor, thermal and battery control, built-in DSP, camera, network, honest diagnostics.</sub><br><br>
<a href="https://github.com/krilikd-factory/AutoSystemBoost/releases/latest"><img src="https://img.shields.io/github/v/release/krilikd-factory/AutoSystemBoost?style=flat-square&label=release&color=16a34a" alt="release"></a>
</td>
</tr>
</table>

### 🔗 How they fit together · Как они связаны

<p align="center">
<a href="https://github.com/krilikd-factory"><img src="https://raw.githubusercontent.com/krilikd-factory/AutoSystemBoost/main/docs/assets/brand/links/stack_top.svg" alt="One system: the full stack" width="100%" align="top"></a>
<a href="https://github.com/krilikd-factory/AutoSystemBoost"><img src="https://raw.githubusercontent.com/krilikd-factory/AutoSystemBoost/main/docs/assets/brand/links/stack_asb.svg" alt="AutoSystemBoost" width="100%" align="top"></a>
<a href="https://github.com/krilikd-factory/KriZygisk"><img src="https://raw.githubusercontent.com/krilikd-factory/AutoSystemBoost/main/docs/assets/brand/links/stack_kz.svg" alt="KriZygisk" width="100%" align="top"></a>
<a href="https://github.com/krilikd-factory/KRILIKD-KERNEL"><img src="https://raw.githubusercontent.com/krilikd-factory/AutoSystemBoost/main/docs/assets/brand/links/stack_kernel.svg" alt="KRILIKD Kernel" width="100%" align="top"></a>
</p>

Each project works on its own; together the kernel hands Zygote to KriZygisk without tracing init, KriZygisk serves ASB's Zygisk features, and ASB reads and steers the kernel's power features.
<br><sub>Каждый проект работает сам по себе; вместе ядро передаёт Zygote в KriZygisk без трассировки init, KriZygisk обслуживает Zygisk-функции ASB, а ASB управляет энергетическими функциями ядра.</sub>

### 💬 Community · Сообщество

- Telegram group with test builds, kernels and support — **[t.me/KRILIKD](https://t.me/KRILIKD)**
- Bugs and ideas — the **Issues** of each repository, with an `asbdiag` report attached
- Made by **[Dima Krylov (@krilikd)](https://github.com/krilikd)**

<p align="center"><sub>KRILIKD FACTORY · OnePlus · root · open source</sub></p>
