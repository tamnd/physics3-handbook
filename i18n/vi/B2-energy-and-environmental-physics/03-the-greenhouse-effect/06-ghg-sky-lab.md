---
title: "Thí nghiệm: nhiệt độ của bầu trời quang"
source: content/B2-energy-and-environmental-physics/03-the-greenhouse-effect/06-ghg-sky-lab.md
source_hash: "56daa80b"
translator: agent
reviewed_by: ""
---

Không khí gửi hồng ngoại xuống mặt đất, cả ngày lẫn đêm. CERES tìm được trung bình $\qty{346.4}{W/m^2}$ trên toàn cầu (@sec:ghg-layer-model). Trong thí nghiệm này, bạn đo nó ngay trong khu vườn nhà mình, bằng một nhiệt kế hồng ngoại chĩa lên bầu trời quang. Nhiệt kế chỉ nhìn thấy cửa sổ từ 8 đến $\qty{14}{µm}$, nơi không khí trong suốt nhất. Vì thế bầu trời cho số đọc lạnh hơn không khí rất nhiều, và số đọc cho biết không khí gửi xuống bao nhiêu trong cửa sổ. Những đêm có độ ẩm khác nhau cho thấy hơi nước khép cửa sổ ấy lại ra sao.

::: lab lab:ghg-clear-sky (Nhiệt độ của bầu trời quang) {kind=home kit=maker}
*Mục tiêu.* Đo bầu trời quang bằng một nhiệt kế hồng ngoại, theo hướng thẳng đứng và ở $\qty{30}{°}$ trên đường chân trời. Làm vào ba buổi tối và ba buổi sáng có độ ẩm khác nhau. Tìm phần của cửa sổ mà lớp không khí phía trên để lọt qua, và hồng ngoại đi xuống từ cả bầu trời.

*Dụng cụ.* Một nhiệt kế hồng ngoại loại đã dùng ở T1 (@sec:htr-radiation). Phần lớn các loại rẻ tiền chỉ nhận dải từ 8 đến $\qty{14}{µm}$, không phải toàn bộ hồng ngoại, và chỉ đo xuống tới $\qty{-30}{°C}$ hoặc $\qty{-50}{°C}$. Một mẫu thông dụng đo từ $\qty{-30}{°C}$ đến $\qty{350}{°C}$, với sai số trong vòng $\qty{3}{°C}$ khi dưới $\qty{-10}{°C}$. Nó làm việc trong khoảng từ $\qty{0}{°C}$ đến $\qty{50}{°C}$, và ở độ ẩm dưới 90 phần trăm [@fluke2013]. Một nhiệt kế và ẩm kế cho không khí, hoặc một điện thoại có ứng dụng thời tiết cho điểm sương của một trạm gần bạn. Một điện thoại có phyphox để đặt góc, một đèn pin, một đồng hồ và một cuốn sổ.

::: safety
Không bao giờ chĩa nhiệt kế vào Mặt Trời hay gần nó, và không bao giờ nhìn về phía nó. Mặt Trời có thể làm hỏng cảm biến, và nó làm hại mắt ngay lập tức. Ban ngày chỉ đo vào lúc sáng sớm hoặc chiều muộn, khi Mặt Trời ở thấp. Chĩa ra xa nó, cách Mặt Trời ít nhất $\qty{45}{°}$. Nhiều nhiệt kế đánh dấu điểm đo bằng tia laser. Hãy tắt tia laser, hoặc dán băng dính che lỗ phát của nó. Không bao giờ chiếu nó vào người, con vật hay máy bay. Ban đêm, hãy làm trên bãi đất trống bằng phẳng mà bạn đã quen, không bao giờ trên mái nhà, và mang theo đèn pin. Không đo khi trời mưa, hoặc khi sương đã đọng trên thấu kính.
:::

*Cách làm.* @fig:ghg-lab-kit cho thấy cách bố trí.

1. *Chỗ đo.* Chọn bãi đất trống, xa tường và cây. Nhiệt kế nhận vào một hình nón rộng khoảng $\qty{7}{°}$: nhà sản xuất ghi vết đo $\qty{125}{mm}$ ở khoảng cách $\qty{1}{m}$ là nói tới hình nón này [@fluke2013]. Giữ mọi mái nhà, cây, dây điện và đèn đường cách ngoài hình nón ít nhất $\qty{15}{°}$.
2. *Nhiệt kế.* Đặt độ phát xạ là 1,00 nếu nhiệt kế của bạn cho phép. Nếu không, hãy ghi lại giá trị cài đặt của nó, thường là 0,95. Để nhiệt kế ở ngoài trời ít nhất 20 phút, cho thân máy nhận nhiệt độ của không khí.
3. *Không khí.* Đo nhiệt độ $T_\text{air}$ của không khí và điểm sương $T_\mathrm{d}$ của nó ở độ cao khoảng $\qty{1.5}{m}$ trên mặt đất. Nếu chỉ có độ ẩm tương đối, hãy tìm điểm sương từ đó bằng @eq:wth-magnus.
4. *Thẳng đứng.* Cầm nhiệt kế cho cân, thấu kính hướng thẳng lên trời. Kiểm tra bằng công cụ đo độ nghiêng của phyphox rằng nó lệch khỏi phương thẳng đứng không quá $\qty{2}{°}$. Đọc năm lần, cách nhau vài giây, và ghi trung bình $T_\text{r}$ của chúng.
5. *Ở $\qty{30}{°}$.* Quay lưng về phía Mặt Trăng, Mặt Trời và các ngọn đèn. Nghiêng nhiệt kế tới $\qty{30}{°}$ trên đường chân trời, và lại đọc năm lần.
6. *Mặt đất và một đám mây.* Đo bãi cỏ dưới chân bạn. Vào một ngày có mây, đo chân của một đám mây ở xa Mặt Trời.
7. *Các ngày đo.* Lặp lại các bước 3 tới 5 vào ba buổi tối quang đãng ở cùng một giờ và vào ba buổi sáng quang đãng. Chọn các độ ẩm càng khác nhau càng tốt. Một buổi tối ngay sau một đợt gió lạnh và khô là tốt nhất.

Nếu màn hình báo số đọc nằm ngoài thang đo, bầu trời lạnh hơn số đọc thấp nhất của nhiệt kế. Hãy ghi lại giới hạn đó. Nó cho một cận trên của hồng ngoại đi xuống.

::: figure fig:ghg-lab-kit {fig=b2-03-lab-kit width=0.95}
Cách bố trí của @lab:ghg-clear-sky. Nhiệt kế nhận vào một hình nón rộng khoảng $\qty{7}{°}$, vẽ theo hướng thẳng đứng và ở $\qty{30}{°}$ trên đường chân trời. Các hình quạt tô xám giữ khoảng trống $\qty{15}{°}$ với cây và ngôi nhà ở mỗi bên của hình nón. Ban ngày Mặt Trời ở thấp, và các lần đo chĩa cách xa nó ít nhất $\qty{45}{°}$.
:::

*Phân tích.* Nhiệt kế biến hồng ngoại tới thấu kính của nó thành một số đọc theo quy tắc của T1, giới hạn trong dải của nó. Gọi $M_\text{b}(T)$ là phần một vật đen ở nhiệt độ $T$ phát ra từ 8 đến $\qty{14}{µm}$ (@tbl:ghg-lab-band). Viết $L$ cho phần thấu kính nhận vào, tính như một dòng trên mỗi mét vuông, sao cho một vật đen ở $T$ cho $L = M_\text{b}(T)$. Một nhiệt kế đặt ở độ phát xạ $\varepsilon_\text{set}$ coi một phần của $L$ là phản xạ từ các vật xung quanh, ở nhiệt độ của chính nó. Nó hiện số đọc $T_\text{r}$ thoả mãn
$$ L = \varepsilon_\text{set}\,M_\text{b}(T_\text{r}) + (1 - \varepsilon_\text{set})\,M_\text{b}(T_\text{air}) . $$ {#eq:ghg-sky-signal}
Với $\varepsilon_\text{set} = 1$, hệ thức này chỉ còn là $L = M_\text{b}(T_\text{r})$. Bầu trời không phản xạ gì, nên $L$ là phần bầu trời gửi xuống.

| $T$ (°C) | $-50$ | $-40$ | $-30$ | $-20$ | $-10$ | 0 | 10 | 20 | 30 | 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $M_\text{b}$ ($\mathrm{W/m^2}$) | 37,1 | 47,7 | 60,3 | 74,8 | 91,5 | 110,4 | 131,6 | 155,1 | 181,0 | 209,3 |

: Phần một vật đen phát ra từ 8 đến $\qty{14}{µm}$, theo định luật Planck. Giữa hai cột, nội suy theo đường thẳng. {#tbl:ghg-lab-band}

Phần lớn hơi nước nằm trong vài kilômét thấp nhất, lớp ấm gần bằng mặt đất. Coi lớp không khí phát xạ trong cửa sổ ở nhiệt độ $T_\text{air}$. Một cột không khí như thế, nếu hấp thụ toàn bộ cửa sổ, sẽ phát ra $M_\text{b}(T_\text{air})$. Khi đó số đọc thẳng đứng cho phần của cửa sổ mà cột không khí hấp thụ, $\varepsilon_\text{z} = L_\text{z}/M_\text{b}(T_\text{air})$. Phần nó để lọt qua từ vũ trụ là $t_\text{z} = 1 - \varepsilon_\text{z}$. Lớp không khí trên cao lạnh hơn, nên $t_\text{z}$ này ra hơi lớn.

Ở $\qty{30}{°}$ trên đường chân trời, một đường ngắm đi qua lượng không khí gấp đôi. Nếu cửa sổ suy giảm như một chùm tia trong chất khí, theo @eq:ghg-beam, thì ở đó nó để lọt qua $t_\text{z}^2$. Số đọc ở $\qty{30}{°}$ kiểm tra điều này.

Cả bầu trời gửi hồng ngoại xuống từ mọi hướng. Một đường ngắm hợp góc $\theta$ với phương thẳng đứng đi qua lượng không khí gấp $1/\mu$ lần, với $\mu = \cos\theta$, và để lọt qua $t_\text{z}^{1/\mu}$. Mặt đất nhận mỗi hướng với trọng số $\cos\theta$. Cộng mọi hướng lại cho phần của cửa sổ mà cả bầu trời để lọt qua,
$$ t_\text{F} = 2\int_0^1 t_\text{z}^{1/\mu}\,\mu\,\mathrm{d}\mu , $$ {#eq:ghg-flux-share}
được cho trong @tbl:ghg-lab-flux. Nó nhỏ hơn $t_\text{z}$, vì phần lớn các đường ngắm đều nghiêng.

| $t_\text{z}$ | 0,2 | 0,3 | 0,4 | 0,5 | 0,6 | 0,7 | 0,8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $t_\text{F}$ | 0,099 | 0,167 | 0,246 | 0,335 | 0,436 | 0,550 | 0,678 |

: Phần $t_\text{F}$ của cửa sổ mà cả bầu trời để lọt qua, theo @eq:ghg-flux-share, ứng với phần $t_\text{z}$ theo hướng thẳng đứng. Nội suy theo đường thẳng. {#tbl:ghg-lab-flux}

Ngoài cửa sổ, các dải của hơi nước và cacbon điôxit đã đen chỉ sau một quãng không khí ngắn. Ở đó bầu trời gửi xuống đúng phần một vật đen ở $T_\text{air}$ sẽ gửi. Trong cửa sổ, nó gửi xuống toàn bộ $M_\text{b}(T_\text{air})$ trừ đi phần $t_\text{F}$. Vậy hồng ngoại đi xuống là
$$ F_\text{down} = \sigma T_\text{air}^4 - t_\text{F}\,M_\text{b}(T_\text{air}) . $$ {#eq:ghg-sky-down}
Hệ thức này đúng cho bầu trời quang, khi không khí ngoài cửa sổ là đen và không khí trong cửa sổ ở $T_\text{air}$.

*Bộ số liệu mẫu.* Các số liệu dưới đây là mô phỏng, không phải đo thật. Chúng lấy từ một mô hình của những buổi tối và buổi sáng quang đãng ở Hà Nội vào mùa thu. Nhiệt kế của mô hình giữ giá trị cài đặt của nhà máy $\varepsilon_\text{set} = 0{,}95$, và đo được xuống tới $\qty{-50}{°C}$. Hãy dùng chúng để thử cách phân tích của bạn trước khi tự lấy số liệu.

| Lượt đo | $T_\text{air}$ (°C) | $T_\mathrm{d}$ (°C) | Thẳng đứng (°C) | Ở $\qty{30}{°}$ (°C) |
| --- | --- | --- | --- | --- |
| 10/10, 21:00 | 26 | 21 | 0,0 | 15,6 |
| 11/10, 08:30 | 27 | 21 | 0,6 | 15,9 |
| 15/11, 21:00 | 22 | 15 | $-17{,}0$ | 3,1 |
| 16/11, 08:30 | 23 | 15 | $-16{,}3$ | 3,9 |
| 12/12, 21:00 | 17 | 8 | $-35{,}4$ | $-12{,}0$ |
| 13/12, 08:30 | 18 | 8 | $-33{,}7$ | $-11{,}0$ |

: Sáu lượt đo mô phỏng của @lab:ghg-clear-sky. Mỗi số đọc là trung bình của năm lần đọc. {#tbl:ghg-lab-runs}

Hãy làm trọn buổi tối ngày 12 tháng 12. Áp suất hơi nước là $p_\mathrm{s}(\qty{8}{°C}) = \qty{10.71}{hPa}$ theo @eq:wth-magnus, và độ ẩm tương đối là $10{,}71/19{,}34 = 55$ phần trăm. Từ @tbl:ghg-lab-band, $M_\text{b}(\qty{-35.4}{°C}) = \qty{53.50}{W/m^2}$ và $M_\text{b}(\qty{17}{°C}) = \qty{148.05}{W/m^2}$. Theo @eq:ghg-sky-signal,
$$ L_\text{z} = 0.95 \times \qty{53.50}{W/m^2} + 0.05 \times \qty{148.05}{W/m^2} = \qty{58.22}{W/m^2} . $$
Vậy $\varepsilon_\text{z} = 58{,}22/148{,}05 = 0{,}393$ và $t_\text{z} = 0{,}607$. Theo hướng thẳng đứng, không khí để lọt qua 61 phần trăm của cửa sổ. Ở $\qty{30}{°}$, số đọc $\qty{-12.0}{°C}$ cho $L_{30} = \qty{91.15}{W/m^2}$, nên phần để lọt qua là $1 - 91{,}15/148{,}05 = 0{,}384$. Một chùm tia trong chất khí sẽ cho $0{,}607^2 = 0{,}368$, khá gần giá trị đó. Từ @tbl:ghg-lab-flux, $t_\text{F} = 0{,}444$, và theo @eq:ghg-sky-down
$$ F_\text{down} = \const{sigma} \times (\qty{290.15}{K})^4 - 0.444 \times \qty{148.05}{W/m^2} = \qty{401.9}{W/m^2} - \qty{65.7}{W/m^2} = \qty{336}{W/m^2} . $$

Các lượt đo khác cho @tbl:ghg-lab-analysis, và @fig:ghg-lab-sky vẽ chúng theo áp suất hơi nước $e$.

| Lượt đo | $e$ (hPa) | $M_\text{b}(T_\text{air})$ | $L_\text{z}$ | $t_\text{z}$ | $t_\text{z}^2$ | $1 - \varepsilon_{30}$ | $t_\text{F}$ | $F_\text{down}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 10/10, 21:00 | 24,82 | 170,64 | 113,41 | 0,335 | 0,112 | 0,144 | 0,195 | 421 |
| 11/10, 08:30 | 24,82 | 173,23 | 114,75 | 0,338 | 0,114 | 0,152 | 0,197 | 426 |
| 15/11, 21:00 | 17,02 | 160,28 | 83,83 | 0,477 | 0,228 | 0,257 | 0,315 | 380 |
| 16/11, 08:30 | 17,02 | 162,87 | 85,07 | 0,478 | 0,228 | 0,258 | 0,315 | 385 |
| 12/12, 21:00 | 10,71 | 148,05 | 58,22 | 0,607 | 0,368 | 0,384 | 0,444 | 336 |
| 13/12, 08:30 | 10,71 | 150,40 | 60,38 | 0,599 | 0,359 | 0,383 | 0,435 | 342 |

: Kết quả phân tích sáu lượt đo mô phỏng của @lab:ghg-clear-sky. $M_\text{b}$, $L_\text{z}$ và $F_\text{down}$ tính bằng $\mathrm{W/m^2}$. {#tbl:ghg-lab-analysis}

::: figure fig:ghg-lab-sky {fig=b2-03-lab-sky width=1}
Sáu lượt đo mô phỏng của @lab:ghg-clear-sky theo áp suất hơi nước của không khí. Bên trái: các số đọc theo hướng thẳng đứng và ở $\qty{30}{°}$, buổi tối là các chấm đặc và buổi sáng là các chấm rỗng. Bên phải: phần $\varepsilon_\text{z}$ của cửa sổ mà không khí theo hướng thẳng đứng hấp thụ, cùng đường thẳng đi qua ba buổi tối. Các số đọc là mô phỏng, không phải đo thật.
:::

*Mô hình.* Càng nhiều hơi nước, bầu trời cho số đọc càng ấm. Theo hướng thẳng đứng, phần bị hấp thụ tăng từ 0,39 ở $\qty{10.71}{hPa}$ lên 0,66 ở $\qty{24.82}{hPa}$. Đường thẳng qua ba buổi tối tăng 0,019 cho mỗi hectopascan, và gặp $e = 0$ gần 0,19. Phần đó của cửa sổ vẫn tối ngay cả khi không có hơi nước. Nó đến từ dải của ôzôn và mép các dải của cacbon điôxit (@sec:ghg-absorbing-gases). Một buổi sáng cho số đọc ấm hơn một chút so với buổi tối hôm trước, vì không khí buổi sáng ấm hơn, nhưng phần $t_\text{z}$ của nó gần như không đổi.

Hồng ngoại đi xuống bằng 84 đến 93 phần trăm của $\sigma T_\text{air}^4$. Mô hình một lớp ở Mục 2 chỉ gửi xuống $\qty{148.8}{W/m^2}$. Lớp không khí thấp nhất, ấm gần bằng mặt đất, gửi xuống phần lớn hồng ngoại đi xuống, như Mục 2 đã thấy. Cửa sổ là khe hở duy nhất, và hơi nước khép nó lại vào những đêm ẩm.

Trong bộ số liệu mô phỏng, bãi cỏ cho số đọc $\qty{14}{°C}$ vào buổi tối ngày 12 tháng 12, thấp hơn không khí $\qty{3}{K}$, và $\qty{24}{°C}$ vào ngày 10 tháng 10. Cỏ phát ra nhiều hồng ngoại hơn phần bầu trời quang gửi trả lại, và phần mất mát lớn nhất khi không khí khô. Đó là lí do sương đọng trên cỏ trước tiên. Cỏ có độ phát xạ gần với giá trị cài đặt 0,95, nên có thể dùng nguyên các số đọc của nó. Một đám mây mô phỏng lúc 10:00 ngày 16 tháng 11, khi không khí ở $\qty{25}{°C}$ và điểm sương là $\qty{15}{°C}$, cho số đọc $\qty{12.4}{°C}$. Một đám mây dày là đen trong cửa sổ, nhưng giá trị cài đặt vẫn có ảnh hưởng. Theo @eq:ghg-sky-signal, cảm biến đã nhận $L = 0{,}95\,M_\text{b}(\qty{12.4}{°C}) + 0{,}05\,M_\text{b}(\qty{25}{°C}) = 0{,}95 \times \qty{137.24}{W/m^2} + 0{,}05 \times \qty{168.05}{W/m^2} = \qty{138.78}{W/m^2}$, lấy từ @tbl:ghg-lab-band. Một vật đen cho giá trị đó ở $\qty{13.1}{°C}$. Không khí khô bốc lên lạnh đi $\qty{9.76}{K/km}$, nên chân mây ở độ cao $(25 - 13{,}1)/9{,}76 = \qty{1.22}{km}$. Điểm sương cho $\qty{125}{m/K} \times \qty{10}{K} = \qty{1250}{m}$ (B1, @eq:wth-cloud-base).

Nhiệt kế giới hạn độ chính xác của kết quả. Dưới $\qty{-10}{°C}$, một số đọc có thể sai tới $\qty{3}{K}$ [@fluke2013]. Nếu số đọc của buổi tối ngày 12 tháng 12 ấm quá $\qty{3}{K}$, ta được $F_\text{down} = \qty{340}{W/m^2}$, lớn hơn khoảng $\qty{4}{W/m^2}$. Độ chính xác được cho với máy ở nhiệt độ từ $\qty{21}{°C}$ đến $\qty{25}{°C}$, nên một đêm lạnh còn thêm phần không chắc chắn. Mô hình của @eq:ghg-sky-down coi không khí ngoài cửa sổ là đen. Trong không khí khô, một phần hồng ngoại ngay ngoài cửa sổ cũng không đen, và khi đó mô hình cho kết quả quá lớn.

*Câu hỏi.* Tìm $F_\text{down}$ từ các buổi tối của chính bạn, và so sánh với bộ số liệu mẫu. Vẽ $\varepsilon_\text{z}$ theo $e$ và tìm độ dốc của đường thẳng của bạn. Kiểm tra xem số đọc ở $\qty{30}{°}$ có khớp với $t_\text{z}^2$ không. Tìm xem $F_\text{down}$ thay đổi bao nhiêu nếu số đọc thẳng đứng của bạn lạnh hơn $\qty{3}{K}$.
:::

Thí nghiệm cho hai con số mà phần bài tập sẽ dùng. Vào buổi tối khô ngày 12 tháng 12, theo hướng thẳng đứng, bầu trời quang để lọt qua 61 phần trăm của cửa sổ, và có $\qty{336}{W/m^2}$ hồng ngoại đi xuống.
