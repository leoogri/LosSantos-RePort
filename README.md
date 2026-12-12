<p align="center">
  <img src="banner.png" width="100%" alt="LosSantos-RePort Banner">
</p>

<h1 align="center">LosSantos-RePort</h1>

<p align="center">
  <a href="https://discord.gg/uAjXx9x23">
    <img src="https://shields.io" alt="Join our Discord">
  </a>
</p>


> **Legal Notice:** Non-profit fan project. No copyrighted games, ISOs, or game assets are hosted or distributed here. Everyone must provide their own legitimate copy from their original physical disc or digital purchase.

**LosSantos-RePort** is a unified custom launcher and multiplayer server suite inspired by *Grand Theft Auto V*, built exclusively for **Real PlayStation 3**, **PC Legacy (Windows 8 / 8.1 / 10)**, and **Android 8.0+** devices powered by **ARM Mali** and **Qualcomm Snapdragon** GPUs (from 2018 devices to modern flagships). *(Sorry Xbox 360, Windows 11, and iOS fans).*

---

### Key Features

* **Real-Time Online Multiplayer with Real Players:** Connect and play in real time with friends and other community players in public or private lobbies (Free Roam, Races, and Heists), available across both **Real PS3 + Android (Mali/Snapdragon)** cross-play sessions and **PC Legacy (Windows 8/10)**.
* **Exclusive Optimization for ARM Mali & Qualcomm Snapdragon (No Google Play Services):**
  * **`LosSantos-RePort-Mali.apk`:** Built exclusively for **Huawei Kirin (e.g., Kirin 710 / Huawei P30 Lite)**, MediaTek Helio/Dimensity, and Exynos GPUs using native ASTC texture compression. Completely independent of Google Play Services (supports EMUI, HarmonyOS, HyperOS, One UI, and ColorOS).
  * **`LosSantos-RePort-Snapdragon.apk`:** Optimized specifically for **Qualcomm Adreno** GPUs with automatic switching between OpenGL ES 3.2 and Vulkan.
* **Legacy Graphics Presets & 30 / 60 / 120 FPS Selector:**
  * Features automatic hardware detection (**Recommended / 2018**) alongside full PC Legacy graphics presets: **Very Low, Low, Medium, High, and Ultra**.
  * **30 FPS** (battery saving), **60 FPS** (smooth standard target for Mali & Snapdragon), and **120 FPS** (unlocked for high-end flagship devices).
  * No artificial device blocks: older or entry-level phones can run the game using the *Very Low / 2018* preset.
* **Two Separate Online Ecosystems (Zero Desync):**
  * **`[PS3 / MALI]` & `[PS3 / ADRENO]` (Real PS3 + Mobile Cross-Play):** Allows real **PS3 Fat, Slim, and Super Slim** consoles (using an original disc and custom DNS) to play online directly alongside Android players.
  * **`[PC LEGACY]` (Windows 8 / 10):** Dedicated online lobbies exclusively for PC players running `LosSantos-RePort.exe` on the **Legacy Edition**.

---

### Minimum System Requirements

| Platform | Operating System | Hardware / Architecture | Notes |
| :--- | :--- | :--- | :--- |
| **Android (Mali / Snapdragon)** | Android 8.0+ (ARM64) | Minimum **3 GB RAM**, OpenGL ES 3.2 / Vulkan | Official baseline test device: **Huawei P30 Lite (Kirin 710)**. |
| **PC (Legacy Edition)** | Windows 8 / 8.1 / 10 (64-bit) | Dual/Quad-Core CPU, DirectX 10/11 GPU | Requires your own legitimate installation of GTA V Legacy. |
| **PlayStation 3** | Official Firmware or CFW/HEN | PS3 Fat, Slim, or Super Slim + Original Disc | Connects via custom DNS network settings. |

---

### Project Status & Roadmap

* [x] Official repository structure and visual identity (platform icons & online lobby badges).
* [x] Active official community server on Discord (`LosSantos-RePort & RePort Hub`).
* [ ] **Phase 1:** Custom DNS server for real **PS3** online connectivity.
* [ ] **Phase 2:** Windows `.exe` launcher and dedicated server for **PC Legacy (Windows 8/10)**.
* [ ] **Phase 3:** Native `.apk` builds for **ARM Mali** and **Qualcomm Snapdragon** (Android 8.0+).

---

### Contributing

Developers experienced in **C++ / C#**, **PS3 DNS reverse engineering**, or **Android NDK / Vulkan / OpenGL ES** are welcome to join our [Discord server](https://discord.gg) or open an issue to collaborate.
