# Changelog

All notable changes to this project will be documented in this file. See [commit-and-tag-version](https://github.com/absolute-version/commit-and-tag-version) for commit guidelines.

## [0.2.1](https://github.com/iop098321qwe/dotfiles-arch/compare/v0.2.0...v0.2.1) (2026-12-30)

### Features

* **conventional-commits:** classify Zensical setup as chore(zensical) ([39fe2d5](https://github.com/iop098321qwe/dotfiles-arch/commit/39fe2d5a19f5f1d35bc118ec2b47aa6decd30dcf))
* **opencode:** add configurable desktop notifications ([5976429](https://github.com/iop098321qwe/dotfiles-arch/commit/5976429835effd346d41325d530dc91708e78896))
* **opencode:** add docs, perf and refactor workflow snippets ([a1c470c](https://github.com/iop098321qwe/dotfiles-arch/commit/a1c470c3e6b9b01601ab5720fcdb47561d88bb29))
* **opencode:** enable Ctrl+J/K in dialogs and slash menus ([6b888af](https://github.com/iop098321qwe/dotfiles-arch/commit/6b888af3bad0fe52c82e42ed6116efcd8bd646ee))
* **opencode:** focus the originating terminal from desktop alerts ([1ab3e87](https://github.com/iop098321qwe/dotfiles-arch/commit/1ab3e87cbf02e6bd82442f7319a68d0730a0beab))
* **opencode:** open the originating session tab from desktop alerts ([6aa8917](https://github.com/iop098321qwe/dotfiles-arch/commit/6aa89174600ad1a794d15bbb38b0f8d83d3c78ad))
* **opencode:** show completion alerts while the terminal is focused ([2703ca2](https://github.com/iop098321qwe/dotfiles-arch/commit/2703ca212e3a9f7c67f14d6dfd1d7b13c282086a))
* **plugins:** update custom Omarchy plugins to 4.6.0 ([d772748](https://github.com/iop098321qwe/dotfiles-arch/commit/d77274804e40efbfe87d2faf9e97f047b5f2f1f5))
* **surfingkeys:** improve tab grouping and live theme refresh ([b283817](https://github.com/iop098321qwe/dotfiles-arch/commit/b283817fa9a70b962c26b8f19123ef129e6edd3d))
* **surfingkeys:** match the Neovim overlay to Ace Vim ([f11c0f0](https://github.com/iop098321qwe/dotfiles-arch/commit/f11c0f0f17da688f24945f83534840400712a0e2))
* **television:** add Sesh workspace discovery and Bash completion ([70bb121](https://github.com/iop098321qwe/dotfiles-arch/commit/70bb121014e66c33cc2b289493d31b681ca7030e))

### Bug Fixes

* **nvim:** avoid Octo prompts on Surfingkeys startup ([ecc48e9](https://github.com/iop098321qwe/dotfiles-arch/commit/ecc48e99e6fde4f01a48bf9a9f2f2ac121910673))
* **nvim:** save Surfingkeys edits before closing with ZZ ([000f916](https://github.com/iop098321qwe/dotfiles-arch/commit/000f9165a9269a7de1476b575db682765635b5fe))
* **opencode:** group pending permissions and dismiss resolved alerts ([e5ee5e6](https://github.com/iop098321qwe/dotfiles-arch/commit/e5ee5e6c9abebdc434d2fa76223b0d63b2112a06))
* **surfingkeys:** default to Ace Vim and open Neovim with Ctrl+Alt+I ([b733a5d](https://github.com/iop098321qwe/dotfiles-arch/commit/b733a5d69fae13b1f01557ed3c90df04501dcfd4))

## [0.2.0](https://github.com/iop098321qwe/dotfiles-arch/compare/v0.1.10...v0.2.0) (2026-12-05)

### Features

* **displaylink:** make driver installation opt-in ([d00f995](https://github.com/iop098321qwe/dotfiles-arch/commit/d00f995b3c96e09c78668d2ea5dc871f0173eeb2))
* **hyprland:** let Omarchy manage per-device display layouts ([03f012e](https://github.com/iop098321qwe/dotfiles-arch/commit/03f012e02d9e2cae15e63f5d47c48be4c1360fe9))
* **package:** remove tealdeer package ([3c66222](https://github.com/iop098321qwe/dotfiles-arch/commit/3c66222d8c7cf0c38b37473ef5d089727be5310d))
* **yazi:** open selected media together in Omaview ([a47271b](https://github.com/iop098321qwe/dotfiles-arch/commit/a47271bcd3ffa8b568bed011d77d40aafcf20e77))

### Bug Fixes

* **chezmoi:** finish applying dotfiles without a reboot prompt ([4d3d401](https://github.com/iop098321qwe/dotfiles-arch/commit/4d3d40138437f08609e46f78f89c59ab7d9cefad))
* **chezmoi:** keep sudo prompts interactive during setup ([bf6d5f9](https://github.com/iop098321qwe/dotfiles-arch/commit/bf6d5f92c23a21db260e2125cb71e7ab36df8cf8))
* **chezmoi:** preserve local default application choices ([628168c](https://github.com/iop098321qwe/dotfiles-arch/commit/628168cba1f37536f37e30a2090ca6ef68dd0e3b))
* **media:** retire obsolete imv integration and managed viewer configs ([0838a5f](https://github.com/iop098321qwe/dotfiles-arch/commit/0838a5ff222bcae4e075c80949e8f75ca436d80b))
* **notion:** leave profile contents under app control ([08e096e](https://github.com/iop098321qwe/dotfiles-arch/commit/08e096eb9af5b90bedf1836b77858624bc90ce2c))
* **notion:** protect the local profile directory ([7d4586f](https://github.com/iop098321qwe/dotfiles-arch/commit/7d4586f96222184b48301adf193964de3885ad73))
* **packages:** let Omarchy manage the OpenCode installation ([2e2f398](https://github.com/iop098321qwe/dotfiles-arch/commit/2e2f398335df9944fd884a00c0571d1718c097a2))
* **skill:** remove diagnose-crash skill from Chezmoi management ([49d6d5c](https://github.com/iop098321qwe/dotfiles-arch/commit/49d6d5c3d983b4664ba6f65562e546474ad0e3b4))

### Documentation

* **agents:** explain how to write changelog-ready commits ([19f9da4](https://github.com/iop098321qwe/dotfiles-arch/commit/19f9da4c75d18850a9b0acf640f3561ae84e509c))
* **notion:** describe profile directory management ([2f3ffc5](https://github.com/iop098321qwe/dotfiles-arch/commit/2f3ffc5a51fd35fe58c2ba0ec8d34f034920b61b))
* **setup:** describe Omarchy 4.6 defaults and setup commands ([b762dee](https://github.com/iop098321qwe/dotfiles-arch/commit/b762deebe4fa3789ec3757b8c828092e83dbdb5e))
* **setup:** remove ZenNotes from the AUR package list ([5d6dec8](https://github.com/iop098321qwe/dotfiles-arch/commit/5d6dec836186cdb6167048319b6a042c07a17f17))

## [0.1.10](https://github.com/iop098321qwe/dotfiles-arch/compare/v0.1.9...v0.1.10) (2026-11-25)

### Features

* **hypr:** add a shortcut to restore the work layout ([24a7c30](https://github.com/iop098321qwe/dotfiles-arch/commit/24a7c30ec51011c8a76ce498e208c44f7090a571))
* **hypr:** add work_layout to restore work windows ([40a862f](https://github.com/iop098321qwe/dotfiles-arch/commit/40a862fe1872ba729f7c0a824a29b57811e28ed5))
* **hypr:** configure work apps and their destinations ([bd9afe5](https://github.com/iop098321qwe/dotfiles-arch/commit/bd9afe502d3ddf500c8d71429bde349585c59d85))
* **imv:** show image position and add J/K navigation ([35f9dfe](https://github.com/iop098321qwe/dotfiles-arch/commit/35f9dfee557b9681d964cb5e6fa02d6c8e49540b))
* **mpv:** add Vim-style playback and playlist shortcuts ([f1513c3](https://github.com/iop098321qwe/dotfiles-arch/commit/f1513c3141a4dd891c4ea36285b521ce00c4f967))
* **mpv:** mirror arrow shortcuts and keep duration visible ([e6e5fdd](https://github.com/iop098321qwe/dotfiles-arch/commit/e6e5fdd0aad3d7c481828fc0f1cf8fe17a857b2c))

## [0.1.9](https://github.com/iop098321qwe/dotfiles-arch/compare/v0.1.8...v0.1.9) (2026-11-17)

### Features

* **monitor:** update mac monitor config ([b0b4018](https://github.com/iop098321qwe/dotfiles-arch/commit/b0b40180536b69a7069f45762180c148c2a4bdd6))

### Bug Fixes

* **espanso:** remove obsolete AUR installation bypass ([36fa34b](https://github.com/iop098321qwe/dotfiles-arch/commit/36fa34b4702799bf2ef88d4bad93c75effa8b479))
* **spicetify:** restore Spotify files without shell functions in Gum ([6526da6](https://github.com/iop098321qwe/dotfiles-arch/commit/6526da62b25e53d820a100c70ebdd49dc0a41340))

## [0.1.8](https://github.com/iop098321qwe/dotfiles-arch/compare/v0.1.7...v0.1.8) (2026-11-13)

### Features

* install portable Surfingkeys theme sync through Chezmoi ([2b4bdfc](https://github.com/iop098321qwe/dotfiles-arch/commit/2b4bdfc9961b3373f182a5854bf30bbf5b75b3b6))
* **notion:** open Calendar tasks in Notion Desktop via Chezmoi ([2dc7c21](https://github.com/iop098321qwe/dotfiles-arch/commit/2dc7c216245c7394e9d0f7e837e333a277f8325a))
* **notion:** sync portable desktop preferences with chezmoi ([1650059](https://github.com/iop098321qwe/dotfiles-arch/commit/16500590fa8c36c8e6b049bd786851c2a2a02023))

### Bug Fixes

* load the Omarchy theme companion in Brave Origin ([175a3b6](https://github.com/iop098321qwe/dotfiles-arch/commit/175a3b644bb0375292dc823c6271fa6cee81f645))
* **notion:** recognize the Calendar .com domain for desktop links ([b65309e](https://github.com/iop098321qwe/dotfiles-arch/commit/b65309e26b7f0846429930df0cc6508b405d97cd))

## [0.1.7](https://github.com/iop098321qwe/dotfiles-arch/compare/v0.1.6...v0.1.7) (2026-11-10)

### Features

* **notion:** replace web app with Omarchy desktop package ([c00caca](https://github.com/iop098321qwe/dotfiles-arch/commit/c00cacac73eab85d2910c53fe9d7bbb15c38ee5c))

## [0.1.6](https://github.com/iop098321qwe/dotfiles-arch/compare/v0.1.5...v0.1.6) (2026-11-06)

### Features

* **package:** remove t3code-bin package from installation ([3de78da](https://github.com/iop098321qwe/dotfiles-arch/commit/3de78da9a329818ad1aa80f080094ff7c29d097c))
* **tmux:** open or focus Daily Summaries per session ([469bf3e](https://github.com/iop098321qwe/dotfiles-arch/commit/469bf3e30d6d50773798e857ccf36146245fbf14))
* **yazi:** use square corners for full borders ([db43982](https://github.com/iop098321qwe/dotfiles-arch/commit/db43982b8bc752ef560e366e2c0f28db5a6598ba))

## [0.1.5](https://github.com/iop098321qwe/dotfiles-arch/compare/v0.1.4...v0.1.5) (2026-11-04)

### Features

* **hypr:** move Amazon access from shortcut to app menu ([502f102](https://github.com/iop098321qwe/dotfiles-arch/commit/502f10245934b544dc84c0484cf2a613caa0e48e))
* **hypr:** move Emby access from shortcut to app menu ([3a49e2e](https://github.com/iop098321qwe/dotfiles-arch/commit/3a49e2ec3e915cff55a6dc601d4610c325d646d4))
* **hypr:** move GitHub access from shortcut to app menu ([439f53e](https://github.com/iop098321qwe/dotfiles-arch/commit/439f53ecb4021d662ccfea7278655263af75e4ef))
* **hypr:** move MakerWorld access from shortcut to app menu ([7691d4c](https://github.com/iop098321qwe/dotfiles-arch/commit/7691d4cd46e3918649c462d3d0ddf87e07fd50bc))
* **hypr:** move Reddit access from shortcut to app menu ([e14d093](https://github.com/iop098321qwe/dotfiles-arch/commit/e14d0936e15d33470f6340a246c03fcfb8118b8c))
* **hypr:** move Suno access from shortcut to app menu ([f05fca0](https://github.com/iop098321qwe/dotfiles-arch/commit/f05fca0b742cd4525de8da02816f656cc43d68f6))
* **hypr:** remove dedicated Bambu Studio launch shortcut ([34f5800](https://github.com/iop098321qwe/dotfiles-arch/commit/34f5800b6b1b29e7eb0a0dd3e6c25118cb58ee5b))
* **hypr:** restore Google Maps shortcut in place of Vesktop ([c6cc7a5](https://github.com/iop098321qwe/dotfiles-arch/commit/c6cc7a5eddbe9cccf71fca958dd7f6aa05d0f432))
* **webapps:** add synced Amazon menu launcher ([66d9fa3](https://github.com/iop098321qwe/dotfiles-arch/commit/66d9fa31912cf6196374b11219c7cd998975abd7))
* **webapps:** add synced Claude menu launcher ([512c855](https://github.com/iop098321qwe/dotfiles-arch/commit/512c85540388c705fbab2a94d38f581bea61ad75))
* **webapps:** add synced Deeptree Matrix menu launcher ([261baf6](https://github.com/iop098321qwe/dotfiles-arch/commit/261baf6ed31be64c2cd4f10e12225231b90d17c1))
* **webapps:** add synced Deeptree Nextcloud menu launcher ([a893310](https://github.com/iop098321qwe/dotfiles-arch/commit/a893310463f731bfa7f5111f4206975345218241))
* **webapps:** add synced Emby menu launcher ([f28a06b](https://github.com/iop098321qwe/dotfiles-arch/commit/f28a06b81c3125bb96370452cad4ce8779c6e5ab))
* **webapps:** add synced Figma menu launcher ([28f35a3](https://github.com/iop098321qwe/dotfiles-arch/commit/28f35a39b58c4df2504b86a1b1df4130f9c5af8f))
* **webapps:** add synced Fizzy menu launcher ([45db067](https://github.com/iop098321qwe/dotfiles-arch/commit/45db0671045464800be45957bff3ba87b5ca078a))
* **webapps:** add synced GitHub menu launcher ([2d00db6](https://github.com/iop098321qwe/dotfiles-arch/commit/2d00db66269c93f4fe171fd6d02983fe4be198a3))
* **webapps:** add synced MakerWorld menu launcher ([5540307](https://github.com/iop098321qwe/dotfiles-arch/commit/55403079b504cd1133348dca8ca5908d59ac1a05))
* **webapps:** add synced Notion Calendar menu launcher ([4a25b34](https://github.com/iop098321qwe/dotfiles-arch/commit/4a25b34f43fbc8dddf3910b4cb2c1162b5537e1d))
* **webapps:** add synced Notion menu launcher ([97ad816](https://github.com/iop098321qwe/dotfiles-arch/commit/97ad8162ade8047739ae78046812ad4f048b4848))
* **webapps:** add synced Proton Mail menu launcher ([dcea171](https://github.com/iop098321qwe/dotfiles-arch/commit/dcea17166533e398431a5221e81644b832cd6a11))
* **webapps:** add synced Reddit menu launcher ([da8d6be](https://github.com/iop098321qwe/dotfiles-arch/commit/da8d6be0c34dcb73894eb2e1ec23f0de945f9cc6))
* **webapps:** add synced Snapchat menu launcher ([23fc623](https://github.com/iop098321qwe/dotfiles-arch/commit/23fc62303036682d468250fea6ef807b584bc544))
* **webapps:** add synced Suno menu launcher ([6c16c8d](https://github.com/iop098321qwe/dotfiles-arch/commit/6c16c8de33aa9c135352f88b924f9cd7bb767ddc))
* **webapps:** add synced Tailscale menu launcher ([2a46b4d](https://github.com/iop098321qwe/dotfiles-arch/commit/2a46b4d486747c3a507f1e18685b904620694775))
* **webapps:** add synced Twitch menu launcher ([ff2f541](https://github.com/iop098321qwe/dotfiles-arch/commit/ff2f541c59874037d2fe7636f5e6eed3bcabc07a))

### Bug Fixes

* **webapps:** encode the Proton Mail icon as PNG ([0cb8efc](https://github.com/iop098321qwe/dotfiles-arch/commit/0cb8efcce4be1023cfdadc7b41d017692cce0f5e))

## [0.1.4](https://github.com/iop098321qwe/dotfiles-arch/compare/v0.1.3...v0.1.4) (2026-10-27)

### Bug Fixes

* **espanso:** let the package manager own installed packages ([8a360ca](https://github.com/iop098321qwe/dotfiles-arch/commit/8a360cac0aab96edac2ce16cc630f6da5b38277f))
* **spicetify:** resolve config include during bootstrap rendering ([bea07ef](https://github.com/iop098321qwe/dotfiles-arch/commit/bea07ef3aec9b96c4ae1a26e2765fd6a8143784e))

## [0.1.3](https://github.com/iop098321qwe/dotfiles-arch/compare/v0.1.2...v0.1.3) (2026-10-27)

### Features

* **rpi-imager:** add raspberry pi imager package as default ([77053af](https://github.com/iop098321qwe/dotfiles-arch/commit/77053affa99a77f68d11b0f1a52022b61f58fdc9))
* **theme:** deploy the Omarchy site companion with Chezmoi ([28b9b9a](https://github.com/iop098321qwe/dotfiles-arch/commit/28b9b9a7f4fd6fa7acec2b752639c4d75c7c9bf3))

### Bug Fixes

* **theme:** deploy the Quattro-compatible companion revision ([364bfb5](https://github.com/iop098321qwe/dotfiles-arch/commit/364bfb56c4416e54581e7225c2783179de750f17))

## [0.1.2](https://github.com/iop098321qwe/dotfiles-arch/compare/v0.1.1...v0.1.2) (2026-10-08)

### Features

* **putty:** add putty package ([86cb239](https://github.com/iop098321qwe/dotfiles-arch/commit/86cb239e4306aee6e3bdafe4c06665b32fd861a8))

### Bug Fixes

* **chezmoi:** restrict Proton Pass bootstrap to init ([a69235a](https://github.com/iop098321qwe/dotfiles-arch/commit/a69235ac34cad3a23bb01b8d6ac26a6323934092))

## [0.1.1](https://github.com/iop098321qwe/dotfiles-arch/compare/v0.1.0...v0.1.1) (2026-10-01)

### Bug Fixes

* **espanso:** change espanso package to espanso-wayland-bin ([588e85b](https://github.com/iop098321qwe/dotfiles-arch/commit/588e85be69c1ace481bb12702835cc7e571f203e))

## [0.1.0](https://github.com/iop098321qwe/dotfiles-arch/compare/v0.0.5...v0.1.0) (2026-09-28)

### Features

* **alacritty:** add alacritty to Quattro ([385fd37](https://github.com/iop098321qwe/dotfiles-arch/commit/385fd3782c0fe648f9c073ae04c25aaeee7fe14d))
* **aria2:** add aria2 package ([320d607](https://github.com/iop098321qwe/dotfiles-arch/commit/320d607d1d8e6c328906132d3af52503363174d0))
* **autostart:** add default autostart config for Quattro ([b0f9995](https://github.com/iop098321qwe/dotfiles-arch/commit/b0f99951290ff779938652f101c3ddd16c785150))
* **autostart:** convert autostart files to Quattro ([8912438](https://github.com/iop098321qwe/dotfiles-arch/commit/8912438553ccd33dcbb97ca85cb9736fd21d09b1))
* **bashrc:** build bashrc on Quattro default ([6a7914e](https://github.com/iop098321qwe/dotfiles-arch/commit/6a7914e7e21587a0d9bf27ab3cf98f1614fe79c9))
* **battery:** enable battery low warning sound ([61bd34f](https://github.com/iop098321qwe/dotfiles-arch/commit/61bd34fed009b3bab328950ad8742499374ca74b))
* **bindings:** convert bindings to Quattro ([b33cdd4](https://github.com/iop098321qwe/dotfiles-arch/commit/b33cdd495e559a7feefa480bff7adc1b45f08592))
* **brave:** remove normal brave from installation ([da3b5bd](https://github.com/iop098321qwe/dotfiles-arch/commit/da3b5bd2ec1872da2b89ce93c3d5c9224177fc9e))
* **btop:** convert btop to Quattro ([10fc2c1](https://github.com/iop098321qwe/dotfiles-arch/commit/10fc2c1dfa517d828f39365f83c0894341485599))
* **chezmoi:** add completion notification ([0b1079e](https://github.com/iop098321qwe/dotfiles-arch/commit/0b1079eb3e3190fd8ab598a440e2bf5e5f537cf9))
* **chezmoi:** add gum spinners to setup tasks ([a0779f5](https://github.com/iop098321qwe/dotfiles-arch/commit/a0779f54b7b9ea478bc6d42ce8bf703dd8d2ccc9))
* **chezmoi:** authenticate GitHub before setup scripts ([d691e75](https://github.com/iop098321qwe/dotfiles-arch/commit/d691e758dc6ea27dbd71760db5eb562bd59ee2ce))
* **chezmoi:** automate Atuin setup with Proton Pass ([3cca8ce](https://github.com/iop098321qwe/dotfiles-arch/commit/3cca8ce98eda11fe268a7c3b2eb275dc798fc2da))
* **chezmoi:** bootstrap Proton Pass CLI before source read ([68de21b](https://github.com/iop098321qwe/dotfiles-arch/commit/68de21b3024d2cc9c34f75371259313b663d1caa))
* **chezmoi:** clone grimoires during setup ([8919f95](https://github.com/iop098321qwe/dotfiles-arch/commit/8919f959b5f57724c44a46c7481c633381df53a6))
* **chezmoi:** install Proton Pass CLI from AUR ([407ab45](https://github.com/iop098321qwe/dotfiles-arch/commit/407ab456135307e985ed23d89960e2229d0024e3))
* **chezmoi:** prompt for reboot after completion ([2e2509c](https://github.com/iop098321qwe/dotfiles-arch/commit/2e2509c8003b60b500372f120b15fea3892dba39))
* **chezmoi:** use gum for Spotify first-run prompts ([190de5d](https://github.com/iop098321qwe/dotfiles-arch/commit/190de5d3baf85ff069421a3ebd520adc79666e81))
* **chezmoi:** warm sudo before GitHub login ([0c3058d](https://github.com/iop098321qwe/dotfiles-arch/commit/0c3058d985715f8fc6131ea61070a9ef9ae8013e))
* **diagnose-crash:** add diagnose-crash skill symlink for Quattro ([7427014](https://github.com/iop098321qwe/dotfiles-arch/commit/7427014b307aaa7d3c125f7bb86eec6b19ae8e9d))
* **elephant:** remove elephant config for Quattro ([a9283cb](https://github.com/iop098321qwe/dotfiles-arch/commit/a9283cba7f88920161fd9b81d4a17d68003ce79d))
* **envs:** remove envs for Quattro ([f0b06c8](https://github.com/iop098321qwe/dotfiles-arch/commit/f0b06c85a66d57f9d655241ccf988d00133a02c9))
* **espanso:** allow bypassing broken AUR install ([50c219f](https://github.com/iop098321qwe/dotfiles-arch/commit/50c219fe7817824a675f9af0b2656cc9a0a2679a))
* **espanso:** change quote expansion to global variable ([f2d697d](https://github.com/iop098321qwe/dotfiles-arch/commit/f2d697dd47c2f56025a1042694991b5eba2e6fc8))
* **espanso:** convert email generation to global variable based ([3db8fc8](https://github.com/iop098321qwe/dotfiles-arch/commit/3db8fc8a4198f3c1749555b192dbf112eec6dd11))
* **espanso:** update espanso config ([2004a0d](https://github.com/iop098321qwe/dotfiles-arch/commit/2004a0d11fb3ccab32605202f68bbf7326a89abc))
* **eza:** convert eza to Quattro ([3bf2cc2](https://github.com/iop098321qwe/dotfiles-arch/commit/3bf2cc288894c5bf573256b46168b3d451ab432a))
* **fastfetch:** remove fastfetch config for Quattro ([887cad9](https://github.com/iop098321qwe/dotfiles-arch/commit/887cad9e158fb69634a0b88a06a8b13a960718f2))
* **fcitx5:** add default fcitx5 config for Quattro ([c0a854d](https://github.com/iop098321qwe/dotfiles-arch/commit/c0a854d8028c0a352d0ab341e5eac7b3faf52a90))
* **ffmpeg:** add ffmpeg package ([767966a](https://github.com/iop098321qwe/dotfiles-arch/commit/767966a510f3be4f421698c16ae8c54a93a77345))
* **font:** enable font change notification ([11c6d30](https://github.com/iop098321qwe/dotfiles-arch/commit/11c6d3091fe610198a6f4d48823a9cb0f5bed9f0))
* **foot:** add default foot config for Quattro ([19e2baf](https://github.com/iop098321qwe/dotfiles-arch/commit/19e2baf220d6cb195e0b3d2c1065b8f11d718662))
* **ghostty:** convert Ghostty to Quattro ([cc8ba7a](https://github.com/iop098321qwe/dotfiles-arch/commit/cc8ba7ae0210bc7b743243622db03b63aec673af))
* **github:** copy Proton Pass password before auth ([4f8dda7](https://github.com/iop098321qwe/dotfiles-arch/commit/4f8dda7deebb41e40598f147e0faf82c64a24653))
* **handbrake:** add handbrake and handbrake-cli packages ([2453590](https://github.com/iop098321qwe/dotfiles-arch/commit/245359084b6a16c46fe57c89fbeed88a380fa169))
* **hypr:** convert aio monitor profile to Lua ([06cb190](https://github.com/iop098321qwe/dotfiles-arch/commit/06cb19039a3380f2d7a487f589fd9d1147a93c62))
* **hypr:** convert lptp monitor profile to Lua ([31f88cd](https://github.com/iop098321qwe/dotfiles-arch/commit/31f88cde5f4c1a8e2b47807964d99933a1740fdb))
* **hyprland:** convert hyprland to Quattro ([6aea0cd](https://github.com/iop098321qwe/dotfiles-arch/commit/6aea0cdd3f039cb4f567a14ff82eefe7c9378b78))
* **hyprlock:** remove hyprlock for Quattro ([e73b55e](https://github.com/iop098321qwe/dotfiles-arch/commit/e73b55e606f0da3084e6120b1b3e374497f1f741))
* **hypr:** render monitor config as Lua ([fd7d436](https://github.com/iop098321qwe/dotfiles-arch/commit/fd7d43687c78e7039d5acc2475a422e9edbd888d))
* **idle:** adjust Quattro idle and lock timeouts ([c10d7de](https://github.com/iop098321qwe/dotfiles-arch/commit/c10d7de2f3c420dffe0ccc4760f91cc4c0ee99ff))
* **input:** convert input config to Quattro ([163d901](https://github.com/iop098321qwe/dotfiles-arch/commit/163d901bbbb6a942a93ccf0f32000aed0acc7ff5))
* **install:** add tuxedo to auto installs ([c0c5f28](https://github.com/iop098321qwe/dotfiles-arch/commit/c0c5f2835891d75a98d70797bdf21640bfa1f504))
* **kitty:** add default kitty config to Quattro ([6f0a9a1](https://github.com/iop098321qwe/dotfiles-arch/commit/6f0a9a15f20a11a3d7e5b72f0d7a0a742fd84bf1))
* **lazyrsync:** add lazyrsync-bin package ([eb29010](https://github.com/iop098321qwe/dotfiles-arch/commit/eb290107b393e4aa54f57f8aaddd96a9084a0c9f))
* **looknfeel:** convert looknfeel to Quattro ([b890773](https://github.com/iop098321qwe/dotfiles-arch/commit/b890773ae84dd7d0d72f78a684f7ff10d949bd7d))
* **looknfeel:** update looknfeel for quattro ([e39a9fd](https://github.com/iop098321qwe/dotfiles-arch/commit/e39a9fdf8fd423c835728abe7d577826eb0fa2a9))
* **miller:** add miller package ([69d62a6](https://github.com/iop098321qwe/dotfiles-arch/commit/69d62a68168d3cb8f8143a78a4ece1b5a948cda2))
* **mimeapps:** include Quattro defaults in mimeapps ([4b489b6](https://github.com/iop098321qwe/dotfiles-arch/commit/4b489b688be0f903b356a23798c0713e23899841))
* **monitors:** add grymm-lptp-08 monitor config ([02eb4d2](https://github.com/iop098321qwe/dotfiles-arch/commit/02eb4d2a36f0aafad1849343268a653c3d8131d8))
* **monitors:** update config to include transform change ([d942ea0](https://github.com/iop098321qwe/dotfiles-arch/commit/d942ea0c6dba684b71e9406fa550abd85364ad2e))
* **monitors:** update monitor config for grymm-lptp-work ([4202d02](https://github.com/iop098321qwe/dotfiles-arch/commit/4202d02c7bda6301ceea53425bb9299ccb2dd440))
* **ncdu:** include ncdu package ([a77319d](https://github.com/iop098321qwe/dotfiles-arch/commit/a77319d878f85823b12e8488c9e3e178b15402d3))
* **nvim:** add neoconf.json Quattro default ([cc84682](https://github.com/iop098321qwe/dotfiles-arch/commit/cc84682267bfba6a620be89db711a6810899aba8))
* **nvim:** add Quattro default remote clipboard ([258eebd](https://github.com/iop098321qwe/dotfiles-arch/commit/258eebd167b4d7233b11ab4548e90319dd4887bd))
* **nvim:** build options on Quattro default ([1356c0a](https://github.com/iop098321qwe/dotfiles-arch/commit/1356c0ab31bd2c25c5e2912352696dee81915e9d))
* **obs-studio:** remove obs-studio configs for Omarchy Quattro ([22d6cb8](https://github.com/iop098321qwe/dotfiles-arch/commit/22d6cb8158adc0984e773ee454dd320132cc1f0a))
* **omarchy:** add vim controls to quickshell overlays ([7225c05](https://github.com/iop098321qwe/dotfiles-arch/commit/7225c0513482855e2596dc9a2026a8b9beaf1283))
* **omarchy:** report cloned plugin drift ([026093a](https://github.com/iop098321qwe/dotfiles-arch/commit/026093a3c248c655cd357f794ca2944cb2730b06))
* **opencode:** convert package-lock to Quattro ([63dea70](https://github.com/iop098321qwe/dotfiles-arch/commit/63dea7038d248425a2425e8d6aa405a5e74f4a7f))
* **opencode:** update opencode snippets ([351f173](https://github.com/iop098321qwe/dotfiles-arch/commit/351f1734df218fb134632cd730325cdb8b3d3eb2))
* **python-curl_cffi:** add package for python-curl_cffi ([7867323](https://github.com/iop098321qwe/dotfiles-arch/commit/7867323ea328fafb2f127f527631e1c83c200e3f))
* **quickshell:** update time display on quickshell ([45a9c40](https://github.com/iop098321qwe/dotfiles-arch/commit/45a9c4073257858634d5c890363f5e1919e8b8e1))
* **readme:** document Quattro bootstrap flow ([810a496](https://github.com/iop098321qwe/dotfiles-arch/commit/810a496d71e540881fbf969290b114476870e5f3))
* **tealdeer:** add tealdeer package ([c75c0ae](https://github.com/iop098321qwe/dotfiles-arch/commit/c75c0ae8d3c8e1402ae5bcf04f980ee38acc9b13))
* **tensaku:** add tensaku Quattro default ([543c6aa](https://github.com/iop098321qwe/dotfiles-arch/commit/543c6aa08df7d32f42a003e3d7b58b8531870db2))
* **texlive:** add texlive-meta for TeX ([a815b5e](https://github.com/iop098321qwe/dotfiles-arch/commit/a815b5e06ccb972fddcca251710da8c57076c32d))
* **theme:** enable theme change notification ([0a59aa8](https://github.com/iop098321qwe/dotfiles-arch/commit/0a59aa898f3536639a6ebdaa8056a981fb54475e))
* **tpm:** setup tmux plugin manager automatically ([f1ea7c0](https://github.com/iop098321qwe/dotfiles-arch/commit/f1ea7c0b4ea23ae40581210ee438aa7691014833))
* **update:** enable update notification ([f98fe54](https://github.com/iop098321qwe/dotfiles-arch/commit/f98fe54712801706c2d9c54f113d6dfd392e4d69))
* **user-dirs:** add user-dirs default to Quattro ([c60de8e](https://github.com/iop098321qwe/dotfiles-arch/commit/c60de8e43037828076af8e3c81448e2e37a9c9cd))
* **uv:** add python package manager uv ([033c6f2](https://github.com/iop098321qwe/dotfiles-arch/commit/033c6f26f2c28d6e43ebbce105748e2c31279530))
* **uwsm:** remove uwsm from Quattro ([3fe6486](https://github.com/iop098321qwe/dotfiles-arch/commit/3fe648609d7fe60fff24d3bb1d1ee437fcd29ae8))
* **voxtype:** add voxtype default to Quattro ([157301b](https://github.com/iop098321qwe/dotfiles-arch/commit/157301bb139a3a7faabb44554ed8504cfd073211))
* **walker:** remove walker from Quattro ([2b715bf](https://github.com/iop098321qwe/dotfiles-arch/commit/2b715bf1883c39e0da720107305cbe9fcbb2b25c))
* **waybar:** remove waybar from Quattro ([19a5b89](https://github.com/iop098321qwe/dotfiles-arch/commit/19a5b892985489a8edc0b39fb8633b1997d819bf))
* **weather:** enable weather boot notification ([539bec5](https://github.com/iop098321qwe/dotfiles-arch/commit/539bec50dacdfaea0bfa481d6a091effc97c1ab7))
* **yazi:** add yazi mount plugin ([0c4bc07](https://github.com/iop098321qwe/dotfiles-arch/commit/0c4bc07475423d3ad610c038bc5fd13c33e66be6))
* **yazi:** automatically install yazi packages on initialization ([face7ab](https://github.com/iop098321qwe/dotfiles-arch/commit/face7abff548d99729fb3cc5ebd58bcd4274f42c))
* **yazi:** install packages by GitHub shorthand ([8bc8ba0](https://github.com/iop098321qwe/dotfiles-arch/commit/8bc8ba0c3adb8ec5d33a82c8eb6f71bb27b866f8))
* **yazi:** remove nextension yazi plugin ([c9e3a52](https://github.com/iop098321qwe/dotfiles-arch/commit/c9e3a52da6b319a8e15f85697fa69d1f0e345fb8))
* **yazi:** remove projects plugin ([530b66f](https://github.com/iop098321qwe/dotfiles-arch/commit/530b66f259ce66ca29102e36749c9e61d11600a4))
* **zellij:** remove zellij from Quattro ([cfd12dd](https://github.com/iop098321qwe/dotfiles-arch/commit/cfd12dd5474986ed8b435b801198669a61e48396))

### Bug Fixes

* **atuin:** show spinners during automated login ([1731101](https://github.com/iop098321qwe/dotfiles-arch/commit/1731101b7e8b6fa8ee60a41a247d735a8773debd))
* **chezmoi:** authenticate sudo before package installs ([00b1fb6](https://github.com/iop098321qwe/dotfiles-arch/commit/00b1fb6a9370358b5833f9dafdfd40517afd86c5))
* **chezmoi:** default optional setup prompts to no ([cfd5ca0](https://github.com/iop098321qwe/dotfiles-arch/commit/cfd5ca08d62bf8d4047c0f1ad1ecf4e7fc785a76))
* **chezmoi:** detect Omarchy Quattro edge by channel ([bf8fe15](https://github.com/iop098321qwe/dotfiles-arch/commit/bf8fe152a048f49cad8e8dfd664fe2a8f3280806))
* **chezmoi:** fix reboot to use omarchy reboot ([c799732](https://github.com/iop098321qwe/dotfiles-arch/commit/c799732f605b65a25636a17432ad262109a7d2bb))
* **chezmoi:** require Omarchy edge before initialization ([77a6aa1](https://github.com/iop098321qwe/dotfiles-arch/commit/77a6aa1353579939d5798e29ee96ae61ec4e61a9))
* **espanso:** avoid blocking chezmoi on startup timeout ([17a352b](https://github.com/iop098321qwe/dotfiles-arch/commit/17a352b1eca2c7952309ae7b7e8e7feb70fa0aa9))
* **espanso:** make installation script idempotent ([942ea2b](https://github.com/iop098321qwe/dotfiles-arch/commit/942ea2bf13e47495823ea54254964f68b8a7b2b5))
* **git:** change name on Git config for Quattro ([ac2e47f](https://github.com/iop098321qwe/dotfiles-arch/commit/ac2e47f4f3f7d6141c385a3287f81ca573ce0388))
* **hypr:** bootstrap monitor Lua profiles ([d524251](https://github.com/iop098321qwe/dotfiles-arch/commit/d5242512be3aa79254b91aee0360015a9bf992cd))
* **hypr:** include monitor defaults in host profiles ([bd75625](https://github.com/iop098321qwe/dotfiles-arch/commit/bd75625683d1166699b2b65c2f43397cb6550c68))
* **hyprland-preview-share-picker:** convert hyprland-preview-share-picker to Quattro ([63dd441](https://github.com/iop098321qwe/dotfiles-arch/commit/63dd441aed094b69ec17c6db7e87778cd62ff5ac))
* **hypr:** preserve monitor profile spacing ([b74db67](https://github.com/iop098321qwe/dotfiles-arch/commit/b74db67cd99c2424d26aeba9c0e0a8f69d455880))
* **hyprsunset:** change hyprsunset to Quattro default ([be5ac44](https://github.com/iop098321qwe/dotfiles-arch/commit/be5ac4497f25e30cc53b130069b29517b68f1f05))
* **imv:** convert imv default to Quattro ([1f8de96](https://github.com/iop098321qwe/dotfiles-arch/commit/1f8de96fb0335ca17b50c26a91e09af8f69de911))
* **lazygit:** adjust lazygit config ([afb9a2b](https://github.com/iop098321qwe/dotfiles-arch/commit/afb9a2b85aa2b2e8753bc3a0317d448a79045379))
* **looknfeel:** reinstate default window borders ([f7db407](https://github.com/iop098321qwe/dotfiles-arch/commit/f7db4070852c28378c5353c80fe6fc1d4a4650f2))
* **monitors:** update monitors to utilize Quattro defaults better/correctly ([271be0f](https://github.com/iop098321qwe/dotfiles-arch/commit/271be0fd21627b29269a0afa4692e9bdccde7177))
* **nvim:** build autocmds config on Quattro default ([bdf4024](https://github.com/iop098321qwe/dotfiles-arch/commit/bdf402474ab87f58f44bf54fb59edd30c6ff85c8))
* **nvim:** convert all-themes to Quattro default ([5efee17](https://github.com/iop098321qwe/dotfiles-arch/commit/5efee17a93d90f574525e4d67c277a71b2f194df))
* **nvim:** convert omarchy-theme-hotreload to Quattro default ([d00b92e](https://github.com/iop098321qwe/dotfiles-arch/commit/d00b92e59a2504a6b246bbc620b6b49b69c9b975))
* **nvim:** convert theme symlink to Quattro ([9951c79](https://github.com/iop098321qwe/dotfiles-arch/commit/9951c795fcdbd1680e2bd954af7dd4c1c513a5e8))
* **omarchy:** remove edge channel enforcement ([79d2065](https://github.com/iop098321qwe/dotfiles-arch/commit/79d2065cc36e5a20eaf243cf8a1f486b00fded7c))
* **quattro:** drop Omarchy 3.x compatibility sections ([b578f99](https://github.com/iop098321qwe/dotfiles-arch/commit/b578f99598f9dd027c5f1a524806611a74278088))
* **spicetify:** guard optional Omarchy hook includes ([cffced7](https://github.com/iop098321qwe/dotfiles-arch/commit/cffced7b653cc39a2d4084f2d93fcaa62268a1d0))
* **spicetify:** retry setup until Spotify first run completes ([cf8a66f](https://github.com/iop098321qwe/dotfiles-arch/commit/cf8a66f72b8ff516b3b14821b6bd29a2ab7d1bb0))
* **spicetify:** stop applying theme customizations ([17d9f96](https://github.com/iop098321qwe/dotfiles-arch/commit/17d9f968b81a7b62ffc58acaf5fb8eeb3b0cbca0))
* **tpm:** use packaged plugin manager paths ([f0e3048](https://github.com/iop098321qwe/dotfiles-arch/commit/f0e3048d692e623270f7bcaf5bc34ac7bb7ccf98))
* **tuxedo:** change to correct AUR package for `tuxedo` ([728365f](https://github.com/iop098321qwe/dotfiles-arch/commit/728365fda29b91f2ee63351debde0ac7ea10c96c))
* **yazi:** fix yazi package installation to be idempotent ([c423e96](https://github.com/iop098321qwe/dotfiles-arch/commit/c423e962cd970a312aa2875a2c17555bfd8db817))
* **yazi:** update packages outside chezmoi state ([c7fb42d](https://github.com/iop098321qwe/dotfiles-arch/commit/c7fb42d4acea2e256f9a0ae30ff0b4db421b82c8))

## [0.0.5](https://github.com/iop098321qwe/dotfiles-arch/compare/v0.0.4...v0.0.5) (2026-08-31)

### Features

* **atuin:** automate installation, configuration, and sync ([f99ff2e](https://github.com/iop098321qwe/dotfiles-arch/commit/f99ff2e8b0d829c8ff53c7f47bc99d182fbf3ca7))

### Bug Fixes

* **atuin:** move atuin to dedicated install script ([2dd299c](https://github.com/iop098321qwe/dotfiles-arch/commit/2dd299c8c27b900cd295dd92117d5eb91da705b4))
## [0.0.4](https://github.com/iop098321qwe/dotfiles-arch/compare/v0.0.2...v0.0.4) (2026-08-26)

### Features

* **install:** consolidate Omarchy package installers ([19d8d69](https://github.com/iop098321qwe/dotfiles-arch/commit/19d8d690a31cdf9c002fa82a357abac2cf4863cd))
* **omarchy:** add native Spicetify theme hook ([186cffd](https://github.com/iop098321qwe/dotfiles-arch/commit/186cffdcf1f66ce60b7f7429107db0de38df5f5a))
* **spicetify:** automate Omarchy setup and apply ([ae07207](https://github.com/iop098321qwe/dotfiles-arch/commit/ae07207c8bf55e1b88cbe1342094d737e9b4359b))

### Bug Fixes

* **spicetify:** bridge Spotify Encore color tokens ([0563657](https://github.com/iop098321qwe/dotfiles-arch/commit/0563657eae26fce14799f3eeef8288fcb97c7193))
## [0.0.3](https://github.com/iop098321qwe/dotfiles-arch/compare/v0.0.2...v0.0.3) (2026-08-25)

### Features

* **install:** consolidate Omarchy package installers ([19d8d69](https://github.com/iop098321qwe/dotfiles-arch/commit/19d8d690a31cdf9c002fa82a357abac2cf4863cd))
## [0.0.2](https://github.com/iop098321qwe/dotfiles-arch/compare/v0.0.1...v0.0.2) (2026-04-27)


### Features

* **config:** remove hyprdynamicmonitors config and installation script ([b53c354](https://github.com/iop098321qwe/dotfiles-arch/commit/b53c354930c2977a50a179d925c26c14957a16b7))

## 0.0.1 (2026-03-01)


### Features

* **installation:** install spicetify ([9c8a3ac](https://github.com/iop098321qwe/dotfiles-arch/commit/9c8a3aca1fbb8ea9bff73b37c37af248060aafc4))
* **script:** add proton mail bridge install script ([5bab009](https://github.com/iop098321qwe/dotfiles-arch/commit/5bab009859990b0c8a7b341679655930ed7a7257))
* **script:** remove run_theme_hook_update script ([4fc67c9](https://github.com/iop098321qwe/dotfiles-arch/commit/4fc67c9dba6e0ca428b9ad11c0c19a31c08fc3f3))


### Bug Fixes

* **ya pkg:** fix install and upgrade ya pkg ([d8342f7](https://github.com/iop098321qwe/dotfiles-arch/commit/d8342f7ed4fc05d402b589d95965443d50799d0c))
