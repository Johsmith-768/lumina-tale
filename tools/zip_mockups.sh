#!/bin/bash
# the drafts folder as a zip of its own (the project zip leaves it out: together they pass the 400 MB limit for sending a file)
cd /home/claude/src && rm -f /home/claude/lumina-tale-mockups.zip && zip -qr /home/claude/lumina-tale-mockups.zip proj/mockups && ls -la /home/claude/lumina-tale-mockups.zip
