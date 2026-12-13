# ZOO TYCOON 2 ULTIMATE COLLECTION DS - BlocksDS build (uses the official default makefile)
BLOCKSDS	?= /opt/blocksds/core

NAME		:= ZooTycoon2UltimateCollection
GAME_TITLE	:= Zoo Tycoon 2 Ultimate Collection DS
GAME_SUBTITLE	:= Zoo management game

# Raw audio samples in data/*.bin are linked into the ROM
BINDIRS		:= data

include $(BLOCKSDS)/sys/default_makefiles/rom_arm9/Makefile
