---
title: Đưa nhiệt lên dốc
source: content/B2-energy-and-environmental-physics/05-heat-pumps-and-buildings/01-bld-cop.md
source_hash: "11bc898b"
translator: agent
reviewed_by: ""
---

Máy điều hòa là một bơm nhiệt quay theo chiều ngược lại. Nó lấy nhiệt từ một căn phòng mát và trao cho một đường phố nóng, ngược với chiều mà nhiệt tự chảy. Mục này đưa nhiệt độ của một căn phòng và một đường phố vào các giới hạn của T1. Sau đó nó hỏi máy thực sự làm việc giữa những nhiệt độ nào, và các máy thật tiến gần giới hạn đến đâu.

## Hai hệ số

T1 đo một cỗ máy loại này bằng hai con số (T1, @eq:frg-cop). Hệ số $K_\mathrm{fr} = Q_\mathrm{c}/W_\mathrm{in}$ đếm nhiệt lấy từ phía lạnh cho mỗi jun công. Hệ số $K_\mathrm{hp} = Q_\mathrm{h}/W_\mathrm{in}$ đếm nhiệt trao cho phía ấm. Năng lượng được bảo toàn, nên $Q_\mathrm{h} = Q_\mathrm{c} + W_\mathrm{in}$ và $K_\mathrm{hp} = K_\mathrm{fr} + 1$ (T1, @eq:frg-plus-one).

Với máy điều hòa, phía lạnh là căn phòng, và $K_\mathrm{fr}$ là con số quan trọng. Nhà sản xuất gọi nó là hệ số hiệu quả năng lượng, EER, khi nó được đo ở một điểm thử. Máy của @fig:bld-opening có
$$ K_\mathrm{fr} = \frac{\qty{3.52}{kW}}{\qty{0.96}{kW}} = 3.67 . $$
Một bảng của Mỹ cho cùng tỉ số đó là 12,5 đơn vị nhiệt Anh cho mỗi oát giờ [@daikin2024, p. 4], và $12{,}5/3{,}412 = 3{,}66$. Đường phố nhận $\qty{4.48}{kW}$, nên $K_\mathrm{hp} = 4{,}67$. Nhiều máy còn có thể chạy ngược vào mùa đông để sưởi ấm căn phòng. Khi đó căn phòng là phía ấm, và $K_\mathrm{hp}$ là con số quan trọng.

Nhiệt trao cho đường phố là nhiệt thật. Một bức tường của một khối căn hộ có mười máy như thế chạy hết công suất trao $\qty{45}{kW}$ cho không khí của đường phố, nhiều hơn lượng mà các máy lấy từ các căn hộ.

## Giới hạn Carnot

::: example ex:bld-carnot (Các giới hạn cho một căn phòng và cho một ngôi nhà)
(a) Một căn phòng được giữ ở $\qty{27}{°C}$ trong khi đường phố ở $\qty{35}{°C}$. Tìm lượng nhiệt lớn nhất mà một máy bất kì có thể lấy từ căn phòng cho mỗi jun công. (b) Ở một nước lạnh, một bơm nhiệt làm ấm nước của sàn lên $\qty{35}{°C}$ bằng nhiệt lấy từ không khí ở $\qty{0}{°C}$. Tìm lượng nhiệt lớn nhất mà nó có thể trao cho mỗi jun.

*Ước lượng.* Độ nâng là $\qty{8}{K}$ ở (a) và $\qty{35}{K}$ ở (b). Cả hai giới hạn đều gần bằng $\qty{300}{K}$ chia cho độ nâng, khoảng 40 và khoảng 9.

*Lời giải.* (a) Giới hạn của một tủ lạnh là $K_\mathrm{fr} \le T_\mathrm{c}/(T_\mathrm{h} - T_\mathrm{c})$ (T1, @eq:sdl-fridge-limit). Với $T_\mathrm{c} = \qty{300.15}{K}$ và $T_\mathrm{h} = \qty{308.15}{K}$,
$$ K_\mathrm{fr} \le \frac{\qty{300.15}{K}}{\qty{8}{K}} = 37.5 . $$
(b) Theo T1, @eq:frg-hp-limit, với $T_\mathrm{h} = \qty{308.15}{K}$ và $T_\mathrm{c} = \qty{273.15}{K}$,
$$ K_\mathrm{hp} \le \frac{\qty{308.15}{K}}{\qty{35}{K}} = 8.80 . $$

*Kiểm tra.* Máy của @fig:bld-opening đạt 3,67, bằng một phần mười giới hạn ở (a). Cả hai giới hạn đều giảm khi độ nâng tăng, và độ nâng nhỏ giữa căn phòng và đường phố làm cho giới hạn ở (a) rất lớn.
:::

Một phần mười giới hạn trông có vẻ kém. Nhưng căn phòng và đường phố không phải là những nhiệt độ mà máy làm việc.

## Độ nâng mà máy thực sự gặp

Nhiệt chỉ chảy từ nóng sang lạnh. Để lấy nhiệt từ căn phòng, môi chất lạnh trong dàn lạnh phải lạnh hơn không khí của phòng. Để trao nhiệt cho đường phố, môi chất lạnh trong dàn nóng phải nóng hơn đường phố. Dàn lạnh còn có một việc thứ hai. Không khí ở $\qty{27}{°C}$ với nhiệt độ bầu ướt $\qty{19}{°C}$, tức không khí thử của các tiêu chuẩn, có điểm sương gần $\qty{14.6}{°C}$. Một dàn lạnh hơn điểm sương làm nước trong không khí ngưng tụ, và căn phòng vừa mát hơn vừa khô hơn.

::: figure fig:bld-ladder {fig=b2-05-ladder width=0.78}
Bậc thang nhiệt độ của một máy điều hòa vào một ngày $\qty{35}{°C}$. Căn phòng ở $\qty{27}{°C}$, và điểm sương của không khí trong phòng là $\qty{14.6}{°C}$. Dàn lạnh được lấy ở $\qty{10}{°C}$ và dàn nóng ở $\qty{45}{°C}$, những giá trị điển hình không lấy từ nhà sản xuất. Căn phòng và đường phố chênh nhau $\qty{8}{K}$, nhưng môi chất lạnh phải nâng nhiệt của nó lên $\qty{35}{K}$.
:::

@fig:bld-ladder vẽ bậc thang này, với các nhiệt độ điển hình của các dàn. Dàn lạnh ở khoảng $\qty{10}{°C}$ và dàn nóng ở khoảng $\qty{45}{°C}$, nên môi chất lạnh nâng nhiệt của nó lên $\qty{35}{K}$ chứ không phải $\qty{8}{K}$. Giới hạn cho các dàn là
$$ K_\mathrm{fr} \le \frac{\qty{283.15}{K}}{\qty{35}{K}} = 8.09 . $$
Máy thật đạt 3,67, bằng 0,45 giới hạn này. T1 đã thấy cùng quy tắc đó cho các bơm nhiệt sưởi ấm nhà: máy thật đạt khoảng một nửa giới hạn của các dàn của nó (T1, @sec:frg-carnot-limits).

Các khoảng chênh ở hai dàn là cùng loại tổn thất như ở động cơ phải sinh công suất của Chương 4 (@def:pwp-endoreversible). Một dàn lớn hơn truyền cùng lượng nhiệt qua một khoảng chênh nhỏ hơn và nâng giới hạn lên. Nhưng nó tốn nhiều đồng và nhôm hơn, và chiếm nhiều chỗ hơn trên tường.

## Một máy thật

Nhà sản xuất máy của @fig:bld-opening cho công suất lạnh tối đa và công suất điện của nó ở nhiều nhiệt độ ngoài trời. @tbl:bld-daikin giữ lại các hàng cho một căn phòng ở $\qty{27}{°C}$. Công suất lạnh tổng được chia thành phần hiển nhiệt, làm mát không khí, và phần còn lại, làm nước trong không khí ngưng tụ.

| Ngoài trời | Công suất lạnh tổng | Phần hiển nhiệt | Công suất điện | $K_\mathrm{fr}$ |
| --- | --- | --- | --- | --- |
| $\qty{20}{°C}$ | $\qty{4.01}{kW}$ | $\qty{3.00}{kW}$ | $\qty{0.74}{kW}$ | 5,42 |
| $\qty{25}{°C}$ | $\qty{3.85}{kW}$ | $\qty{2.93}{kW}$ | $\qty{0.82}{kW}$ | 4,70 |
| $\qty{30}{°C}$ | $\qty{3.68}{kW}$ | $\qty{2.86}{kW}$ | $\qty{0.89}{kW}$ | 4,13 |
| $\qty{32}{°C}$ | $\qty{3.61}{kW}$ | $\qty{2.84}{kW}$ | $\qty{0.91}{kW}$ | 3,97 |
| $\qty{35}{°C}$ | $\qty{3.52}{kW}$ | $\qty{2.80}{kW}$ | $\qty{0.96}{kW}$ | 3,67 |
| $\qty{40}{°C}$ | $\qty{3.36}{kW}$ | $\qty{2.73}{kW}$ | $\qty{1.04}{kW}$ | 3,23 |
| $\qty{46}{°C}$ | $\qty{1.72}{kW}$ | $\qty{1.65}{kW}$ | $\qty{0.59}{kW}$ | 2,92 |

: Công suất lạnh tối đa và công suất điện của một máy điều hòa hai cụm $\qty{3.52}{kW}$ theo nhiệt độ ngoài trời, cho một căn phòng ở $\qty{27}{°C}$ với nhiệt độ bầu ướt $\qty{19}{°C}$ [@daikin2024, p. 19]. Hàng ở $\qty{35}{°C}$ là điểm định mức. Cột cuối là công suất lạnh tổng chia cho công suất điện. {#tbl:bld-daikin}

::: figure fig:bld-cop {fig=b2-05-cop width=0.85 interactive=bld-cop}
Hệ số $K_\mathrm{fr}$ theo nhiệt độ ngoài trời, cho một căn phòng ở $\qty{27}{°C}$. Đường cong trên là giới hạn Carnot của căn phòng và đường phố. Đường cong giữa là giới hạn của các dàn, với dàn lạnh ở $\qty{10}{°C}$ và dàn nóng cao hơn đường phố $\qty{10}{K}$. Các chấm là máy của @tbl:bld-daikin. Trên $\qty{40}{°C}$, máy tự bảo vệ và chạy ở một nửa công suất lạnh. Trong hình động, bạn chọn nhiệt độ của căn phòng, của đường phố và các khoảng chênh ở các dàn.
:::

@fig:bld-cop đặt các hàng của bảng cạnh hai giới hạn. Mọi đường cong đều giảm khi đường phố nóng lên, vì độ nâng tăng. Từ $\qty{20}{°C}$ đến $\qty{40}{°C}$, máy giảm từ 5,42 xuống 3,23. Giới hạn của các dàn giảm từ 14,2 xuống 7,1 trong cùng khoảng đó, và máy luôn ở giữa 0,38 và 0,46 giới hạn ấy. Công suất lạnh của nó cũng giảm, từ 4,01 xuống $\qty{3.36}{kW}$, đúng lúc căn phòng cần nhiều nhất. Trên $\qty{40}{°C}$, máy tự cắt bớt công suất lạnh để bảo vệ máy nén.

Phần còn lại của giới hạn đi đâu? Một phần công bị mất trong máy nén, trong động cơ của nó, do ma sát và do khí rò ngược qua pít tông. Một phần mất ở van tiết lưu, nơi sinh ra entropy (T1, @sec:frg-vapour-compression). Và một phần chạy hai quạt, $\qty{29}{W}$ trong nhà và $\qty{46}{W}$ ngoài trời [@daikin2024, p. 4]. Các quạt dùng 8 phần trăm của $\qty{0.96}{kW}$ và không đưa chút nhiệt nào lên dốc.

Việc làm khô không hề nhỏ. Ở điểm định mức, phần hiển nhiệt là $\qty{2.80}{kW}$ trong $\qty{3.52}{kW}$. Phần $\qty{0.72}{kW}$ còn lại, bằng một phần năm lượng nhiệt mà máy chuyển, đến từ hơi nước ngưng tụ trên dàn và chảy ra ngoài qua một ống. Trong mùa hè ẩm của Hà Nội, không khí khô hơn ấy là một phần lí do khiến căn phòng có máy lạnh dễ chịu.

::: check chk:bld-cop
1. Một máy nhận $\qty{0.89}{kW}$ và chuyển $\qty{3.68}{kW}$ ra khỏi một căn phòng. Tìm $K_\mathrm{fr}$, $K_\mathrm{hp}$ và nhiệt trao cho đường phố.
2. Tìm giới hạn Carnot của việc làm lạnh cho một căn phòng ở $\qty{25}{°C}$ và một đường phố ở $\qty{35}{°C}$.
3. Vì sao dàn lạnh phải lạnh hơn điểm sương của căn phòng?
4. Vì sao công suất lạnh của một máy giảm vào những ngày nóng nhất?
:::
