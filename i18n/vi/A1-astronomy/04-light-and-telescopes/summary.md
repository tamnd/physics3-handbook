---
title: Tóm tắt
source: content/A1-astronomy/04-light-and-telescopes/summary.md
source_hash: "02a9e2c7"
translator: agent:m1ch12
reviewed_by: ""
---

- Ánh sáng và thông lượng. Ánh sáng là một sóng điện từ, và trong chân không $c = \lambda\nu$ (@eq:tel-wave). Thông lượng là công suất trên mỗi đơn vị diện tích, $F = P/A$ (@eq:tel-flux).
- Định luật nghịch đảo bình phương. Một nguồn có độ trưng $L$ cho thông lượng $F = L/(4\pi r^2)$ ở khoảng cách $r$ (@eq:tel-inverse-square), nên $L = 4\pi r^2 F$ (@eq:tel-luminosity). Mặt Trời cho $\qty{586}{W/m^2}$ ở Sao Hỏa và $\qty{1.505}{W/m^2}$ ở Sao Hải Vương (@sec:tel-flux-and-luminosity).
- Cấp sao. Thang của Pogson đặt $m_{X,1} - m_{X,2} = -2{,}5 \log_{10}(F_{X,1}/F_{X,2})$ (@eq:tel-magnitude-difference). Năm cấp sao ứng với hệ số 100 về thông lượng, và cấp sao lớn hơn nghĩa là ngôi sao mờ hơn. Sirius sáng hơn Polaris 3,48 cấp sao.
- Thông lượng cộng được, cấp sao thì không. Alpha Centauri A và B, ở $-0{,}01$ và $1{,}33$, cùng nhau cho $-0{,}29$ (@eq:tel-sum, @ex:tel-double-star).
- Các dải và điểm không. Mỗi dải $X$ có một điểm không $F_{X,0}$, và $m_X = -2{,}5 \log_{10}(F_X/F_{X,0})$ (@eq:tel-zero-point). Trong dải $V$, Mặt Trời ra $-26{,}76$, gần với giá trị của JPL Horizons (@sec:tel-magnitudes).
- Thu ánh sáng. Một khẩu độ đường kính $D$ thu $P = F\pi D^2/4$ (@eq:tel-collected-power), nên hai khẩu độ khác nhau $\Delta m = 5 \log_{10}(D_1/D_2)$ (@eq:tel-gain). Ống nhòm $\qty{50}{mm}$ được lợi 4,27 cấp sao so với mắt $\qty{7}{mm}$ (@ex:tel-binoculars).
- Giới hạn và ảnh. Trong một mô hình không có mất mát, một kính thiên văn $\qty{20}{cm}$ đạt tới khoảng cấp 13,3. Một ngôi sao ở góc $\theta$ so với trục cho ảnh ở $s = f\theta$ trong mặt phẳng tiêu (@eq:tel-image-scale).
- Độ phân giải. Một khẩu độ tròn trải một ngôi sao thành một ảnh nhiễu xạ Airy (@eq:tel-airy), và hai ngôi sao được thấy tách rời đến tận $\theta_\mathrm{R} = 1{,}22\lambda/D$ (@eq:tel-rayleigh). Hubble tách được $\qty{0.052}{″}$ ở $\qty{500}{nm}$, tức $\qty{98}{m}$ trên Mặt Trăng. Đĩa của một hành tinh như Sao Mộc ở $\qty{10}{pc}$ cần một khẩu độ khoảng $\qty{1.3}{km}$ (@ex:tel-jupiter).
- Độ nhòe khí quyển. Không khí làm nhòe một ngôi sao nhìn từ mặt đất thành $\theta_\mathrm{s} \approx \lambda/r_0$ (@eq:tel-seeing). Quang học thích ứng đo các nếp nhăn của mặt sóng và xóa chúng bằng một gương biến dạng. Hai kính thiên văn cách nhau một đường đáy $B$ cho thấy chi tiết đến tận $\theta \approx \lambda/B$ (@eq:tel-interferometer).
- Trên khắp phổ. Không khí cho ánh sáng đi xuống mặt đất qua một cửa sổ quang học và một cửa sổ vô tuyến (@sec:tel-across-spectrum). Trên mỗi mét vuông ở mực nước biển có $\Sigma = p/g = \qty{10329}{kg/m^2}$ không khí (@eq:tel-air-column).
- Tia X và sóng dài. Tia X giảm theo $N = N_0 e^{-\kappa\Sigma}$ (@eq:tel-attenuation), và một nửa số tia X $\qty{10}{keV}$ đã mất ở độ cao $\qty{63.6}{km}$, nên kính thiên văn tia X bay trên tên lửa và vệ tinh. Sóng vô tuyến dài, nên FAST thấy ít chi tiết hơn Hubble 2000 lần (@ex:tel-fast-hubble).
- Bài thực hành. Đếm các ngôi sao trong một ô của chòm Lạp Hộ cho cấp sao giới hạn của bầu trời bạn. Không khí làm một ngôi sao mờ đi $kX$ cấp sao, với $X = 1/\cos z$ (@eq:tel-airmass, @eq:tel-extinction) và $k = 0{,}28$ ở mực nước biển. Ba lần đếm mô phỏng cho $4{,}50 \pm 0{,}25$ (@lab:tel-dark-sky).
- Quan niệm sai lầm. Kính thiên văn không chủ yếu dùng để phóng đại. Cấp sao lớn hơn nghĩa là ngôi sao mờ hơn. Sự lấp lánh đến từ không khí, không phải từ ngôi sao. Kính thiên văn lên không gian để ở trên không khí, không phải để gần các ngôi sao hơn. Ánh sáng sao giảm theo bình phương khoảng cách. Kính thiên văn vô tuyến thu ánh sáng, không phải âm thanh (@sec:tel-misconceptions).

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| thông lượng | $F$ | $P/A$ | $\mathrm{W/m^2}$ |
| thông lượng từ một nguồn điểm | $F$ | $L/(4\pi r^2)$ | $\mathrm{W/m^2}$ |
| độ trưng | $L$ | $4\pi r^2 F$ | $\mathrm{W}$ |
| hiệu hai cấp sao | $m_{X,1} - m_{X,2}$ | $-2{,}5 \log_{10}(F_{X,1}/F_{X,2})$ | 1 |
| cấp sao biểu kiến | $m_X$ | $-2{,}5 \log_{10}(F_X/F_{X,0})$ | 1 |
| công suất thu được | $P$ | $F\pi D^2/4$ | $\mathrm{W}$ |
| độ lợi theo cấp sao | $\Delta m$ | $5 \log_{10}(D_1/D_2)$ | 1 |
| khoảng cách từ ảnh đến trục | $s$ | $f\theta$ | $\mathrm{m}$ |
| giới hạn Rayleigh | $\theta_\mathrm{R}$ | $1{,}22\lambda/D$ | $\mathrm{rad}$ |
| bề rộng của ảnh trong độ nhòe khí quyển | $\theta_\mathrm{s}$ | $\approx \lambda/r_0$ | $\mathrm{rad}$ |
| chi tiết nhỏ nhất của một giao thoa kế | $\theta$ | $\approx \lambda/B$ | $\mathrm{rad}$ |
| khối lượng không khí trên một đơn vị diện tích | $\Sigma$ | $p/g$ | $\mathrm{kg/m^2}$ |
| số photon còn lại sau cột $\Sigma$ | $N$ | $N_0 e^{-\kappa\Sigma}$ | 1 |
| khối khí quyển | $X$ | $1/\cos z$ | 1 |
| cấp sao nhìn qua không khí | $m_V$ | $m_{V,0} + kX$ | 1 |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lambda$ | bước sóng | @sec:tel-flux-and-luminosity |
| $\nu$ | tần số của ánh sáng | @sec:tel-flux-and-luminosity |
| $F$ | thông lượng | @sec:tel-flux-and-luminosity |
| $L$ | độ trưng | @sec:tel-flux-and-luminosity |
| $r$ | khoảng cách từ một nguồn điểm | @sec:tel-flux-and-luminosity |
| $m_X$ | cấp sao biểu kiến trong dải $X$ | @sec:tel-magnitudes |
| $F_{X,0}$ | điểm không của dải $X$ | @sec:tel-magnitudes |
| $D$ | đường kính của khẩu độ | @sec:tel-light-gathering |
| $f$ | tiêu cự của vật kính | @sec:tel-light-gathering |
| $\theta$ | góc của một ngôi sao so với trục | @sec:tel-light-gathering |
| $\theta_\mathrm{R}$ | giới hạn Rayleigh | @sec:tel-resolution |
| $\theta_\mathrm{s}$ | bề rộng của ảnh một ngôi sao trong độ nhòe khí quyển | @sec:tel-resolution |
| $r_0$ | tham số Fried | @sec:tel-resolution |
| $B$ | đường đáy của giao thoa kế | @sec:tel-resolution |
| $\Sigma$ | khối lượng không khí trên một đơn vị diện tích | @sec:tel-across-spectrum |
| $\kappa$ | hệ số suy giảm khối lượng | @sec:tel-across-spectrum |
| $p$ | áp suất của không khí | @sec:tel-across-spectrum |
| $X$ | khối khí quyển | @sec:tel-dark-sky-lab |
| $z$ | góc tính từ thiên đỉnh | @sec:tel-dark-sky-lab |
| $k$ | độ mờ đi do không khí trên mỗi khối khí quyển, tính theo cấp sao | @sec:tel-dark-sky-lab |
| $m_{V,0}$ | cấp sao trong dải $V$ trên lớp không khí | @sec:tel-dark-sky-lab |
