#ifndef PROJECT_CONF_H_
#define PROJECT_CONF_H_

#define LOG_CONF_LEVEL_RPL   LOG_LEVEL_INFO
#define LOG_CONF_LEVEL_APP   LOG_LEVEL_INFO

// Şart değil. rpl-lite/rpl-conf.h zaten tanımlı. Ama ileride git güncellemesi etkilemesin diye buraya da ekledim.
#define RPL_CONF_MOP RPL_MOP_NON_STORING

// UDP ile veri gönderme aralığını bilerek hızlı yaptım ki, darboğazlar oluşsun.
#define SEND_INTERVAL (CLOCK_SECOND / 2)

// forward için RPL istatistikleri
#define UIP_CONF_STATISTICS 1
#endif
