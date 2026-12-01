#!/usr/bin/env bash

packages=(
  7zip
  aria2
  btop
  diffnav
  entr
  ffmpeg
  firefox
  git
  git-delta
  github-cli
  glow
  handbrake
  handbrake-cli
  harper
  intel-media-driver
  miller
  moreutils
  ncdu
  nmap
  nodejs
  notion-desktop
  npm
  odt2txt
  openscad
  pandoc-cli
  proton-vpn-gtk-app
  putty
  python-curl_cffi
  rpi-imager
  solaar
  speedtest-cli
  tailscale
  tealdeer
  television
  texlive-meta
  tmux
  trash-cli
  ttf-jetbrains-mono-nerd
  uv
  wireshark-cli
  wireshark-qt
  xorg-xhost
  yazi
  yt-dlp
)

aur_packages=(
  bambustudio-appimage
  betterbird-bin
  blesh-git
  brave-origin-bin
  gitflow-avh
  lazyrsync-bin
  lazyssh-bin
  ocx
  powershell-bin
  proton-pass-bin
  sesh-bin
  ttl-bin
  tmux-plugin-manager
  tuxedo-bin
  vesktop-bin
)

for package in "${packages[@]}"; do
  printf 'Ensuring %s is installed...\n' "$package"
  omarchy pkg add "$package" || exit 1
done

for package in "${aur_packages[@]}"; do
  printf 'Ensuring AUR package %s is installed...\n' "$package"
  omarchy pkg aur add "$package" || exit 1
done
