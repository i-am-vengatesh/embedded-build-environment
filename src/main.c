#include <stdint.h>

/* Simple ARM Cortex-M4 bare-metal application */

volatile uint32_t firmware_status = 0;

int main(void)
{
    firmware_status = 1;

    while (1)
    {
        /* Firmware main loop */
    }

    return 0;
}
