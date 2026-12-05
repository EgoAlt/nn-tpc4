# nn-tpc4

Code for Homework 4 (TPC 4) of Nanotechnologies and Nanoelectronics at Instituto Superior Técnico (IST), 2026/27: "Turn the heat in your circuit into your advantage". The group's circuit is a CPU core with a hotspot. The report puts low-barrier magnetic tunnel junctions (MTJs) next to the hotspot, where the core's own heat makes them flip faster and so give more random bits per second. This script computes that bit rate and draws the report's plot.

## Layout

- `bitrate_plot.py`: computes the random bits per second from one MTJ against the core's power, from idle to 30 W. It marks the idle rate, the rate at the 105 °C junction limit where the clock throttles, and the 25 W core that the throttle never lets the chip reach. It prints the rate at idle, at the 100 °C and 105 °C limits and at 25 W, and writes the report's figure, `bitrate.png`, plus a vector copy, `bitrate.pdf`.

## Running it

```
python3 bitrate_plot.py
```

Needs Python 3 with NumPy and Matplotlib. It runs in a few seconds and writes both files to the current folder.

## The model

The core's temperature follows its power through one thermal resistance (week 4 lecture, slide 8):

$$T = T_{\text{room}} + R_{\text{th}}\,P$$

The model assumes that the MTJ sits above the core at the core's temperature. Its bit rate follows Eq. (2) of Vodenicarevic et al. (2017):

$$F = \tfrac{3}{2}\,f_0 \exp\!\left(-\frac{\Delta E}{k_B T}\right)$$

| Input | Value | Source |
|---|---|---|
| Thermal resistance, $R_{\text{th}}$ | 93 K / 25 W = 3.72 K/W | Hamann et al. (2007): a 25 W core runs 93 K above room temperature |
| Room temperature, $T_{\text{room}}$ | 25 °C | the scene 8 card of the week-4 slides |
| Attempt frequency, $f_0$ | 1 GHz | Vodenicarevic et al. (2017) |
| Energy barrier, $\Delta E$ | 12.58 $k_B T_0$, with $T_0$ = 300 K | Vodenicarevic et al. (2017), measured at room temperature. The paper does not print $T_0$, so 300 K is our reading. It gives their own 5 kHz rate. |
| Junction limit | 100 to 105 °C, then the clock throttles | the scene 1 card of the week-4 slides |

At idle (25 °C), one MTJ gives 4773 bit/s. The clock throttles from 20.2 W (100 °C), where the rate is 12.7 times idle, and the core cannot pass 21.5 W (105 °C), where it is 14.6 times idle. With no throttle, the 25 W core would reach 118 °C and 20.3 times idle.
