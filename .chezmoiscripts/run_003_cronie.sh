#!/usr/bin/env bash

# Install cronie
omarchy pkg add cronie || exit 1

# Enable and start the cronie service
sudo systemctl enable --now cronie.service
