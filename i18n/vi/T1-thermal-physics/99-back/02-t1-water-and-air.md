---
title: Nước, không khí và các thang nhiệt độ
source: content/T1-thermal-physics/99-back/02-t1-water-and-air.md
source_hash: "32dd5b7d"
translator: agent
reviewed_by: ""
---

Các bài thực hành và ví dụ của cuốn sách này dùng nước và không khí hết lần này đến lần khác. Trang này gom các tính chất của chúng ở một trạng thái, \qty{20}{°C} và \qty{101.325}{kPa}, và cho biết mỗi giá trị được biết chính xác đến đâu. Với nước và không khí, độ bất định là số mà nguồn nêu, với hệ số phủ $k = 2$, tức là bao gồm khoảng \qty{95}{\%} các trường hợp.

## Nước

| Tính chất | Giá trị ở \qty{20}{°C} | Độ bất định | Nguồn |
| --- | --- | --- | --- |
| khối lượng riêng $\rho$ | \qty{998.207}{kg/m^3} | \qty{0.001}{kg/m^3} | [@lemmon2026; @patek2009] |
| nhiệt dung riêng $c_p$ | \qty{4184}{J/(kg.K)} | \qty{0.1}{\%} | [@lemmon2026; @patek2009] |
| tốc độ âm thanh | \qty{1482.3}{m/s} | \qty{0.005}{\%} | [@lemmon2026; @patek2009] |
| độ dẫn nhiệt $k$ | \qty{0.598}{W/(m.K)} | \qty{0.7}{\%} | [@lemmon2026; @iapws2011cond] |
| hệ số nở khối $\alpha_V$ | \qty{2.07e-4}{K^{-1}} | không nêu | độ dốc của khối lượng riêng [@lemmon2026] |
| hệ số nén đẳng nhiệt $\kappa_T$ | \qty{4.59e-10}{Pa^{-1}} | không nêu | độ dốc của khối lượng riêng [@lemmon2026] |
| áp suất hơi bão hòa | \qty{2.339}{kPa} | dưới \qty{0.02}{\%} | [@lemmon2026; @iapws2018] |
| nhiệt hóa hơi riêng $L_\mathrm{v}$ | \qty{2453.5}{kJ/kg} | \qty{0.4}{kJ/kg} | [@lemmon2026; @iapws2003unc] |

Nhiệt dung thay đổi một chút theo nhiệt độ. Phần lớn các ví dụ của cuốn sách lấy \qty{4186}{J/(kg.K)}, giá trị ở gần \qty{17}{°C}, khác với bảng \qty{0.05}{\%}. Chương 5 lấy độ dẫn nhiệt ở \qty{300}{K}, nơi nó bằng \qty{0.613}{W/(m.K)} [@bergman2011].

Vài tính chất thuộc về những trạng thái khác:

- Nước đá tan ở \qty{0}{°C} và \qty{101.325}{kPa} với $L_\mathrm{f} = \qty{333.4(2)}{kJ/kg}$, và mỗi kilôgam nhận thêm entropy \qty{1.2207(7)}{kJ/(kg.K)} [@feistel2006]. Các chữ số trong ngoặc là độ bất định chuẩn [@iapws2009ice].
- Ở \qty{100}{°C}, $L_\mathrm{v} = \qty{2256.4}{kJ/kg}$, cũng với độ bất định \qty{0.4}{kJ/kg} [@lemmon2026; @iapws2003unc].
- Điểm ba nằm ở \qty{273.16}{K} và \qty{611.657}{Pa}, còn điểm tới hạn ở \qty{647.096}{K} và \qty{22.064}{MPa} [@wagner2002].

## Không khí khô

| Tính chất | Giá trị ở \qty{20}{°C} | Độ bất định | Nguồn |
| --- | --- | --- | --- |
| khối lượng riêng $\rho$ | \qty{1.204}{kg/m^3} | \qty{0.1}{\%} | [@lemmon2000] |
| nhiệt dung riêng $c_p$ | \qty{1006}{J/(kg.K)} | \qty{1}{\%} | [@lemmon2000] |
| nhiệt dung riêng $c_V$ | \qty{718}{J/(kg.K)} | \qty{1}{\%} | [@lemmon2000] |
| tỉ số $\gamma = c_p/c_V$ | 1,40 | không nêu | từ hai giá trị trên |
| tốc độ âm thanh | \qty{343.4}{m/s} | \qty{0.2}{\%} | [@lemmon2000; @cramer1993] |
| độ dẫn nhiệt $k$ | \qty{0.0259}{W/(m.K)} | dưới \qty{3}{\%} | [@huber2011gases] |
| khối lượng mol $M$ | \qty{28.96}{g/mol} | nhỏ hơn chữ số cuối | [@lemmon2000] |
| số phân tử trong một mét khối | \qty{2.50e25}{m^{-3}} | nhỏ hơn chữ số cuối | $p/(k_\mathrm{B}T)$ |
| tốc độ căn quân phương | \qty{502}{m/s} | nhỏ hơn chữ số cuối | @eq:gas-rms-speed |

Các chương làm tròn vài giá trị trong số này, như \qty{1005}{J/(kg.K)} và \qty{343}{m/s}. Phần làm tròn nhỏ hơn độ bất định trong bảng. Không khí trong phòng còn chứa hơi nước. Một phân tử nước nhẹ hơn phân tử trung bình của không khí, nên không khí ẩm có khối lượng riêng nhỏ hơn. Ở \qty{20}{°C}, chênh lệch nhiều nhất là \qty{0.9}{\%}.

## Các thang nhiệt độ

Gọi $T$ là nhiệt độ tính bằng kelvin, $\theta$ là số đọc theo °C và $\theta_\mathrm{F}$ là số đọc theo độ Fahrenheit. Khi đó
$$ \theta = T - \qty{273.15}{K} , \qquad \theta_\mathrm{F} = 1.8\,\theta + 32 , \qquad \theta = \frac{\theta_\mathrm{F} - 32}{1.8} . $$ {#eq:t1-scales}
Ở đây $\theta$ đứng cho con số của nó theo độ Celsius. Một *độ chênh* \qty{1}{K} là một độ chênh \qty{1}{°C} và 1,8 độ Fahrenheit. Một số kĩ sư ở Mỹ dùng thang Rankine. Thang này bắt đầu ở độ không tuyệt đối và đếm theo bước của độ Fahrenheit, nên số đọc của nó là $1{,}8\,T$.

| | K | °C | °F |
| --- | --- | --- | --- |
| độ không tuyệt đối | 0 | −273,15 | −459,67 |
| nitơ sôi | 77,36 | −195,79 | −320,4 |
| hai số đọc Celsius và Fahrenheit bằng nhau | 233,15 | −40 | −40 |
| nước đá tan | 273,15 | 0 | 32 |
| một căn phòng | 293,15 | 20 | 68 |
| cơ thể người | 310,15 | 37 | 98,6 |
| nước sôi | 373,12 | 99,97 | 211,95 |

Hai chuyển pha của nước và sự sôi của nitơ tính ở \qty{101.325}{kPa}. Định nghĩa của thang Celsius là chính xác, và hệ số 1,8 cùng số 32 cũng vậy (@sec:tem-absolute-zero).
