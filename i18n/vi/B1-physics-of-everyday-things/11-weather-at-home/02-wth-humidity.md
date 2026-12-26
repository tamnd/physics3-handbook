---
title: Nước trong không khí
source: content/B1-physics-of-everyday-things/11-weather-at-home/02-wth-humidity.md
source_hash: "40e78a20"
translator: agent
reviewed_by: ""
---

Cuối đông, Hà Nội có thể ướt át mà không có một giọt mưa. Sàn nhà đổ mồ hôi, tường nhỏ nước, và quần áo phơi mãi không khô. Một tuần trước đó, ở nhiệt độ gần như thế, không khí lại khô và hanh. Chỗ khác nhau là hơi nước trong không khí, thứ ta không nhìn thấy. Mục này đo nó bằng hai con số, độ ẩm tương đối và điểm sương, và tìm xem khi nào giọt nước phải hình thành.

## Áp suất của hơi nước

Không khí là một hỗn hợp khí, và theo định luật Dalton, mỗi khí trong hỗn hợp góp áp suất riêng phần của nó vào áp suất tổng (@eq:gas-dalton). Hơi nước là một trong các khí đó. Ta kí hiệu áp suất riêng phần của nó là $p_\mathrm{v}$, [áp suất hơi nước]{.idx} của không khí. Theo @eq:gas-partial, nó bằng áp suất tổng nhân với tỉ lệ số phân tử là nước. Vào một buổi chiều hè ở Hà Nội, $p_\mathrm{v}$ khoảng $\qty{30}{hPa}$ trong tổng số khoảng $\qty{1005}{hPa}$. Vậy cứ 100 phân tử thì có 3 phân tử nước.

Hơi nước không thể tăng mãi. Chương 7 đã thấy rằng trên một mặt nước phẳng, hơi nước dừng lại ở áp suất hơi bão hoà $p_\mathrm{s}(T)$ (@def:bol-saturation). Nếu không khí chứa nhiều hơn, phần hơi dư sẽ ngưng thành giọt trên bất kì bề mặt nào nó gặp. Tỉ số giữa lượng không khí đang chứa và lượng nó có thể chứa là con số mà bản tin thời tiết đưa ra.

::: definition def:wth-relative-humidity (Độ ẩm tương đối)
**Độ ẩm tương đối** $\varphi$ của không khí ở nhiệt độ $T$ so sánh áp suất riêng phần của hơi nước trong nó với áp suất bão hoà ở $T$:
$$ \varphi = \frac{p_\mathrm{v}}{p_\mathrm{s}(T)} . $$ {#eq:wth-rh}
Nó được tính bằng phần trăm. Không khí có $\varphi = 100\,\%$ là không khí bão hoà.
:::

Độ ẩm tương đối phụ thuộc vào nhiệt độ cũng nhiều như vào lượng nước. Làm ấm không khí thì $p_\mathrm{s}$ tăng trong khi $p_\mathrm{v}$ giữ nguyên, nên $\varphi$ giảm. Làm lạnh nó thì $\varphi$ tăng.

## Công thức cho áp suất bão hoà

Muốn tìm $\varphi$, ta cần $p_\mathrm{s}$ ở mọi nhiệt độ. Một cái bảng cũng dùng được, nhưng các nhà khí tượng dùng một công thức. Năm 1844, Gustav Magnus đo áp suất hơi của nước và khớp số liệu của mình bằng hàm mũ của một tỉ số [@magnus1844]. Với các hệ số khớp tốt nhất với số liệu hiện đại [@alduchov1996], công thức có dạng
$$ p_\mathrm{s}(T) = \qty{6.1094}{hPa} \times \exp\left(\frac{17.625\,T}{243.04 + T}\right) , $$ {#eq:wth-magnus}
với $T$ là số độ C. Đây là [công thức Magnus]{.idx}. Ở $\qty{0}{°C}$, hàm mũ bằng 1, và $p_\mathrm{s} = \qty{6.11}{hPa}$.

Công thức này tốt tới đâu? @fig:wth-saturation a vẽ áp suất bão hoà của bộ dữ liệu `water-properties` [@lemmon2026], và hình b vẽ sai số của công thức so với dữ liệu đó. Từ $\qty{0}{°C}$ tới $\qty{50}{°C}$, công thức sai lệch không quá $0{,}26\,\%$ so với dữ liệu. Ở $\qty{30}{°C}$, dữ liệu cho $\qty{42.47}{hPa}$ và công thức cho $\qty{42.37}{hPa}$. Như vậy là tốt hơn nhiều so với mức mà bất kì bản tin thời tiết nào cần. Công thức cũng có đúng dạng mà định luật Clausius và Clapeyron (@eq:bol-cc) dự đoán, như @exr:wth-magnus-cc cho thấy.

::: figure fig:wth-saturation {fig=b1-11-saturation width=1 interactive=wth-dew-point}
(a) Áp suất hơi bão hoà của nước từ $\qty{0}{°C}$ tới $\qty{40}{°C}$ [@lemmon2026], cùng với không khí của @ex:wth-dew-point. Ở $\qty{30}{°C}$ và $\varphi = 70\,\%$, áp suất hơi nước là $\qty{29.7}{hPa}$. Đường cong xuống tới áp suất đó ở $\qty{23.9}{°C}$, chính là điểm sương. (b) Sai số của công thức Magnus @eq:wth-magnus so với dữ liệu, tính bằng phần trăm.
:::

## Điểm sương

Bây giờ hãy làm lạnh một mẫu không khí mà không thêm hay bớt nước, ở cùng áp suất tổng. Áp suất hơi nước của nó giữ nguyên, còn $p_\mathrm{s}$ giảm theo nhiệt độ. Tới một nhiệt độ nào đó hai đại lượng gặp nhau, và không khí bão hoà. Làm lạnh thêm nữa thì giọt nước hình thành. Trong @fig:wth-saturation a, việc làm lạnh đẩy điểm biểu diễn không khí sang trái cho tới khi nó chạm đường cong.

::: definition def:wth-dew-point (Điểm sương)
**Điểm sương** $T_\mathrm{d}$ của không khí là nhiệt độ mà tại đó nó trở nên bão hoà khi được làm lạnh, với áp suất và lượng nước không đổi. Áp suất hơi nước của nó bằng áp suất bão hoà ở điểm sương: $p_\mathrm{v} = p_\mathrm{s}(T_\mathrm{d})$.
:::

Vậy điểm sương đo chính lượng nước, dù nhiệt độ là bao nhiêu. Với @eq:wth-rh, độ ẩm tương đối là $\varphi = p_\mathrm{s}(T_\mathrm{d})/p_\mathrm{s}(T)$. Thay công thức Magnus vào tỉ số này, lấy lôgarit rồi giải ra $T_\mathrm{d}$:
$$ T_\mathrm{d} = \frac{243.04\,u}{17.625 - u} , \qquad u = \ln\varphi + \frac{17.625\,T}{243.04 + T} , $$ {#eq:wth-dew-point}
vẫn với nhiệt độ tính bằng độ C và $\varphi$ viết dưới dạng phân số.

::: example ex:wth-dew-point (Cốc nước vào một buổi chiều hè)
Không khí ở $\qty{30}{°C}$ với $\varphi = 70\,\%$. Một cốc nước phải lạnh tới đâu thì giọt nước mới đọng trên nó?

*Ước lượng.* Gần nhiệt độ phòng, $p_\mathrm{s}$ tăng gấp đôi sau khoảng mỗi $\qty{12}{K}$ (@sec:bol-boiling-point). Ta cần $p_\mathrm{s}$ giảm còn $0{,}7$ giá trị ban đầu, khoảng một nửa của một lần giảm một nửa, tức là thấp hơn khoảng $\qty{6}{K}$. Điểm sương gần $\qty{24}{°C}$.

*Lời giải.* Theo @eq:wth-magnus, $p_\mathrm{s}(30) = \qty{42.37}{hPa}$, nên $p_\mathrm{v} = 0{,}70 \times 42{,}37 = \qty{29.66}{hPa}$. Với @eq:wth-dew-point,
$$ u = \ln 0.70 + \frac{17.625 \times 30}{243.04 + 30} = -0.3567 + 1.9365 = 1.5799 , $$
$$ T_\mathrm{d} = \frac{243.04 \times 1.5799}{17.625 - 1.5799} = \qty{23.9}{°C} . $$

*Kiểm tra.* @eq:wth-magnus ở $\qty{23.9}{°C}$ cho $\qty{29.6}{hPa}$, đúng bằng áp suất hơi nước của không khí. Nước máy vào mùa hè Hà Nội ở gần $\qty{28}{°C}$, nên cốc vẫn khô. Thêm đá vào thì cốc mờ đi từ lâu trước khi nước xuống tới $\qty{0}{°C}$.
:::

Quy tắc này cũng đúng theo chiều ngược lại. Không khí được làm ấm giữ nguyên điểm sương và mất bớt độ ẩm tương đối.

::: example ex:wth-warmed (Một buổi sáng mát ấm dần lên)
Lúc rạng sáng, không khí ở $\qty{10}{°C}$ với $\varphi = 90\,\%$. Tới buổi chiều nó đã ấm lên $\qty{25}{°C}$ và không nhận thêm nước. Độ ẩm tương đối của nó bây giờ là bao nhiêu?

*Ước lượng.* Từ $\qty{10}{°C}$ tới $\qty{25}{°C}$, $p_\mathrm{s}$ tăng gấp đôi hơn một lần một chút. Vậy $\varphi$ giảm còn ít hơn một nửa một chút, gần $40\,\%$.

*Lời giải.* Theo @eq:wth-magnus, $p_\mathrm{s}(10) = \qty{12.26}{hPa}$ và $p_\mathrm{s}(25) = \qty{31.62}{hPa}$. Áp suất hơi nước là $0{,}90 \times 12{,}26 = \qty{11.03}{hPa}$ và không đổi. Khi đó
$$ \varphi = \frac{\qty{11.03}{hPa}}{\qty{31.62}{hPa}} = 0.349 = 34.9\,\% . $$

*Kiểm tra.* Theo @eq:wth-dew-point, điểm sương giữ ở $\qty{8.4}{°C}$ suốt cả ngày. Độ ẩm tương đối giảm hơn một nửa, dù không có chút nước nào rời khỏi không khí.
:::

Sương, sương mù và tường ẩm đều đến từ cùng một bước: một thứ gì đó làm lạnh không khí xuống dưới điểm sương của nó. Vào một đêm quang mây, cỏ toả nhiệt lên bầu trời và lạnh đi dưới điểm sương của không khí, và sương đọng trên cỏ. Một cốc nước đá làm điều tương tự trong một phút. T1 cho thấy vì sao khi đó nước phải rời khỏi không khí: trên mức bão hoà, hơi nước có thế hoá học cao hơn (@ex:phs-evaporation). Ở Hà Nội, những ngày ẩm cuối đông mà người ta gọi là nồm tới sau một đợt rét. Tường và sàn vẫn còn lạnh khi không khí ấm và ẩm từ biển tràn vào. Điểm sương của không khí đó cao hơn nhiệt độ của tường, và nước chảy thành dòng trên tường. @exr:wth-nom theo dõi một tuần như vậy trong dữ liệu.

## Độ ẩm trong một ngày

@fig:wth-day trở lại ngày 5 tháng 7 năm 2024, ngày ở đầu chương. Hình a vẽ hai áp suất của @eq:wth-rh từ các bản tin, bằng công thức Magnus. Áp suất hơi nước $p_\mathrm{s}(T_\mathrm{d})$ hầu như không đổi suốt ngày; nó nằm trong khoảng từ 30 tới $\qty{36}{hPa}$. Áp suất bão hoà ở nhiệt độ không khí tăng từ $\qty{34}{hPa}$ lúc rạng sáng lên $\qty{56}{hPa}$ vào đầu buổi chiều.

::: figure fig:wth-day {fig=b1-11-day width=1}
Độ ẩm trong một ngày ở Nội Bài, 5 tháng 7 năm 2024, từ các bản tin nửa giờ một lần [@smith2011]. (a) Áp suất bão hoà ở nhiệt độ của không khí, và áp suất hơi nước, cả hai theo @eq:wth-magnus. (b) Độ ẩm tương đối: $94\,\%$ lúc rạng sáng, $53\,\%$ từ 13:30 tới 14:30.
:::

Vậy độ ẩm tương đối ở hình b giảm từ $94\,\%$ lúc rạng sáng xuống $53\,\%$ lúc 13:30, dù lượng nước trong không khí giữ nguyên. Lúc rạng sáng, không khí chỉ cách điểm sương của nó chưa tới một độ, và bản tin lúc 6:00 ghi có mù. Các bậc thang trên đường cong đến từ các bản tin: chúng cho $T$ và $T_\mathrm{d}$ theo độ nguyên. Gần $\qty{25}{°C}$, $p_\mathrm{s}$ tăng khoảng $6\,\%$ cho mỗi kelvin. Vậy một điểm sương có thể sai nửa độ cho $\varphi$ chính xác tới khoảng $\pm 3\,\%$. Muốn nói về lượng nước trong không khí, điểm sương là con số tốt hơn.

## Nóng ẩm

Vì sao $\qty{34}{°C}$ ở Hà Nội lại khó chịu hơn $\qty{34}{°C}$ ở sa mạc? Khi trời nóng, cơ thể thải nhiệt bằng cách đổ mồ hôi, và mồ hôi chỉ làm mát da khi nó bay hơi (@sec:bdy-keeping-warm). Tốc độ nước rời khỏi da được quyết định bởi một khoảng chênh. Đó là hiệu giữa áp suất hơi nước ở làn da ướt, gần $p_\mathrm{s}(\qty{35}{°C}) = \qty{56}{hPa}$, và áp suất hơi nước của không khí. Trong không khí khô, khoảng chênh này rộng. Lúc 13:00 ngày 5 tháng 7, không khí chứa $\qty{30}{hPa}$, nên khoảng chênh chỉ còn rộng khoảng một nửa. Phần lớn mồ hôi nhỏ giọt xuống thay vì làm mát da.

**Chỉ số nhiệt** đặt một con số cho cảm giác này. Steadman dựng một mô hình người mặc quần áo đi bộ trong bóng râm, mất nhiệt qua da và hơi thở [@steadman1979]. Với mỗi nhiệt độ và độ ẩm, ông tìm nhiệt độ của không khí khô hơn mà cho cùng một cảm giác. Cơ quan Khí tượng Quốc gia Hoa Kỳ tính chỉ số nhiệt bằng một biểu thức khớp với các bảng của ông theo độ F [@rothfusz1990; @nws2022heatindex]. @fig:wth-heat-index vẽ nó theo độ C.

::: figure fig:wth-heat-index {fig=b1-11-heat-index width=0.9}
Chỉ số nhiệt của Cơ quan Khí tượng Quốc gia Hoa Kỳ theo nhiệt độ không khí, với độ ẩm tương đối 40, 60 và $80\,\%$ [@nws2022heatindex]. Đường nét đứt đánh dấu chỉ số nhiệt bằng nhiệt độ. Chấm là Nội Bài lúc 13:00 ngày 5 tháng 7 năm 2024: $\qty{34}{°C}$ và $56\,\%$, với chỉ số nhiệt $\qty{41}{°C}$.
:::

Lúc 13:00 ngày 5 tháng 7, không khí ở $\qty{34}{°C}$ với điểm sương $\qty{24}{°C}$, nên $\varphi = 56\,\%$ và chỉ số nhiệt là $\qty{41}{°C}$. Ở $\qty{35}{°C}$ và $60\,\%$, chỉ số là $\qty{45}{°C}$, cao hơn nhiệt độ không khí mười độ. Chỉ số này giả định có bóng râm và gió nhẹ. Dưới nắng gắt, cơ thể nhận thêm nhiều nhiệt hơn, và gánh nặng thật sự cao hơn con số đó.

::: check chk:wth-humidity
1. Không khí ở $\qty{25}{°C}$ chứa hơi nước với áp suất $\qty{15.8}{hPa}$, và $p_\mathrm{s}(25) = \qty{31.7}{hPa}$. Độ ẩm tương đối của nó là bao nhiêu?
2. Ngày 5 tháng 7 năm 2024, độ ẩm tương đối giảm từ $94\,\%$ xuống $53\,\%$ trong khoảng từ rạng sáng tới đầu buổi chiều. Không khí có mất nước không? Chuyện gì đã xảy ra?
3. Một lon nước lấy từ tủ lạnh ra, ở $\qty{8}{°C}$, mờ hơi nước ngay lập tức ở Hà Nội vào tháng 7. Trong đợt không khí lạnh tháng 1 năm 2024, với điểm sương $\qty{4}{°C}$, nó vẫn khô. Vì sao?
:::
