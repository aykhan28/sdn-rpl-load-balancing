CONTIKI_PROJECT = udp-client udp-server
all: $(CONTIKI_PROJECT)

CONTIKI = $(abspath $(dir $(lastword $(MAKEFILE_LIST)))../third_party/contiki-ng)

# RPL-Lite, non-storing mod (SDN root'un kaynak yönlendirmesi için)
MAKE_ROUTING = MAKE_ROUTING_RPL_LITE

include $(CONTIKI)/Makefile.include
