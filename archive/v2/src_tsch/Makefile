CONTIKI_PROJECT = udp-client udp-server
all: $(CONTIKI_PROJECT)

CONTIKI = $(abspath $(dir $(lastword $(MAKEFILE_LIST)))../../third_party/contiki-ng)
MAKE_ROUTING = MAKE_ROUTING_RPL_CLASSIC
MAKE_MAC = MAKE_MAC_TSCH
MODULES += $(CONTIKI_NG_SERVICES_DIR)/orchestra

include $(CONTIKI)/Makefile.include
