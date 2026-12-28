---
title: Nhiệt dung và sự mất cân bằng
source: content/B2-energy-and-environmental-physics/02-the-earths-energy-balance/05-ebl-imbalance.md
source_hash: "482b2834"
translator: agent
reviewed_by: ""
---

Cân bằng ở @sec:ebl-balance là một trạng thái dừng. Nó cho biết hành tinh dừng lại ở đâu, chứ không cho biết nó tới đó nhanh hay chậm. Khi ánh nắng hay khí quyển thay đổi, hành tinh mất cân bằng trong một thời gian, và nó nóng lên hoặc nguội đi. Tốc độ phụ thuộc vào lượng nhiệt nó phải tích trữ để đổi nhiệt độ. Mục này thêm nhiệt dung đó vào, tìm thời gian một hành tinh cần để ổn định, và đọc xem Trái Đất ngày nay lệch khỏi cân bằng bao xa.

## Nhiệt dung của khí hậu

Gió và sóng khuấy lớp nước trên cùng của đại dương. Chúng giữ một lớp sâu vài chục mét ở gần như cùng một nhiệt độ, gọi là lớp xáo trộn. Bên dưới lớp này nước lạnh hơn và chỉ trộn với mặt nước một cách chậm chạp. Muốn mặt biển nóng thêm một kelvin, cả lớp xáo trộn phải nóng lên theo.

::: definition def:ebl-heat-capacity (Nhiệt dung của khí hậu)
**Nhiệt dung của khí hậu** $c_\mathrm{a}$ là năng lượng làm một mét vuông bề mặt, cùng với lớp vật chất nóng lên theo nó, nóng thêm một kelvin. Với một lớp xáo trộn bằng nước có độ sâu $H$, khối lượng riêng $\rho$ và nhiệt dung riêng $c$,
$$ c_\mathrm{a} = \rho c H . $$ {#eq:ebl-ca}
Đơn vị của nó là $\mathrm{J/(m^2 K)}$.
:::

Lấy một lớp xáo trộn $H = \qty{70}{m}$, một giá trị mô hình, với $\rho = \qty{1000}{kg/m^3}$ và $c = \qty{4180}{J/(kg K)}$. Khi đó $c_\mathrm{a} = \qty{1000}{kg/m^3} \times \qty{4180}{J/(kg K)} \times \qty{70}{m} = \qty{2.93e8}{J/(m^2 K)}$. Không khí bên trên chứa ít hơn nhiều. Toàn bộ khối lượng của nó là $\qty{5.1e18}{kg}$ [@williams2024earth], khoảng $\qty{1.0e4}{kg}$ trên mỗi mét vuông. Với $c = \qty{1004}{J/(kg K)}$, cả cột không khí chứa $\qty{1.0e7}{J/(m^2 K)}$, bằng một lớp nước dày $\qty{2.4}{m}$. Đại dương quyết định nhịp độ.

## Phương trình của một hành tinh đang nóng lên

Một hành tinh có nhiệt dung nóng lên với tốc độ bằng khoảng chênh giữa phần nó nhận vào và phần nó phát ra. Trên mỗi mét vuông,
$$ c_\mathrm{a} \frac{\mathrm{d}T}{\mathrm{d}t} = F_\text{in} - F_\text{out} , $$ {#eq:ebl-warming}
với $F_\text{in} = (S_0/4)(1-\alpha)$ và $F_\text{out} = \sigma T^4$ đối với vật đen. Khi hai vế bằng nhau, $T$ đứng yên ở $T_\mathrm{e}$, như ở @sec:ebl-balance.

Khoảng chênh $\qty{1}{W/m^2}$ làm lớp xáo trộn $\qty{70}{m}$ nóng lên với tốc độ $\qty{1}{W/m^2}/\qty{2.93e8}{J/(m^2 K)} = \qty{3.41e-9}{K/s}$. Trong một năm dài $\qty{3.156e7}{s}$, con số đó là $\qty{0.108}{K}$. Một khoảng chênh nhỏ, kéo dài hàng chục năm, cộng lại thành vài kelvin.

Khoảng chênh không giữ nguyên. Khi hành tinh nóng lên, nó phát ra nhiều hơn, và khoảng chênh khép lại. Gần $T_\mathrm{e}$, phần phát ra tăng theo đường thẳng, với độ dốc của $\sigma T^4$:
$$ F_\text{out} \approx \sigma T_\mathrm{e}^4 + \lambda_\mathrm{c} (T - T_\mathrm{e}) , \qquad \lambda_\mathrm{c} = 4\sigma T_\mathrm{e}^3 . $$ {#eq:ebl-lambda}
Tại $T_\mathrm{e} = \qty{255.4}{K}$, $\lambda_\mathrm{c} = 4 \times \qty{5.670e-8}{W/(m^2 K^4)} \times (\qty{255.4}{K})^3 = \qty{3.78}{W/(m^2 K)}$. Mỗi kelvin nóng thêm làm phát ra thêm $\qty{3.78}{W/m^2}$. Chương 3 gọi độ dốc này là phản hồi Planck, và tìm hiểu khí quyển thay đổi nó ra sao.

## Thời gian hồi phục

Cho ánh nắng được hấp thụ tăng một bước $\Delta F$, và đặt $\Delta T = T - T_\mathrm{e}$. Kết hợp @eq:ebl-warming với @eq:ebl-lambda ta được $c_\mathrm{a}\,\mathrm{d}\Delta T/\mathrm{d}t = \Delta F - \lambda_\mathrm{c}\Delta T$. Đây là phương trình của một cốc trà nguội dần trong phòng, mà T1 đã giải (T1, @eq:htr-cooling; math3:N4). Hành tinh ổn định ở $\Delta T_\infty = \Delta F/\lambda_\mathrm{c}$, khi khoảng chênh đã khép lại. Từ nhiệt độ ban đầu $T_0$, nó tiến dần tới nhiệt độ cuối $T_\infty$ theo
$$ T(t) = T_\infty + (T_0 - T_\infty)\,e^{-t/\tau} , \qquad \tau = \frac{c_\mathrm{a}}{\lambda_\mathrm{c}} . $$ {#eq:ebl-relax}
Thời gian hồi phục $\tau$ là thời gian cần để đi được 63 phần trăm quãng đường, vì $1 - e^{-1} = 0{,}63$. Với lớp xáo trộn $\qty{70}{m}$,
$$ \tau = \frac{\qty{2.93e8}{J/(m^2 K)}}{\qty{3.78}{W/(m^2 K)}} = \qty{7.75e7}{s} = \qty{2.46}{yr} . $$
@fig:ebl-step cho thấy hành tinh khép dần khoảng chênh sau một bước tăng $\qty{1}{W/m^2}$.

::: figure fig:ebl-step {fig=b2-02-step width=0.9 interactive=ebl-relax}
Sự nóng lên của một hành tinh mô hình sau khi ánh nắng được hấp thụ tăng một bước $\qty{1}{W/m^2}$ tại $t = 0$, theo @eq:ebl-relax. Lớp xáo trộn sâu $\qty{70}{m}$ và $\lambda_\mathrm{c} = \qty{3.78}{W/(m^2 K)}$, nên $\tau = \qty{2.46}{yr}$. Đường nét đứt là điểm cuối, cao hơn lúc đầu $\qty{0.265}{K}$. Các đường chấm chấm đánh dấu 63 phần trăm quãng đường tại $t = \tau$. Đường mảnh đi từ gốc toạ độ có độ dốc ban đầu, $\Delta F/c_\mathrm{a}$. Trong hình động, các thanh trượt chọn độ sâu của lớp xáo trộn và bước tăng $\Delta F$.
:::

::: example ex:ebl-relax (Một bước tăng một oát)
Ánh nắng được hấp thụ của hành tinh mô hình tăng thêm $\Delta F = \qty{1}{W/m^2}$ và giữ nguyên ở đó. Lấy $c_\mathrm{a} = \qty{2.93e8}{J/(m^2 K)}$ và $\lambda_\mathrm{c} = \qty{3.78}{W/(m^2 K)}$. Tìm độ nóng lên cuối cùng, và độ nóng lên sau 1 năm và sau 5 năm.

*Ước lượng.* Lúc đầu hành tinh nóng lên $\qty{0.108}{K}$ mỗi năm. Điểm cuối cao hơn một phần tư kelvin một chút. Vậy nó tới đó trong vài năm.

*Lời giải.* Độ nóng lên cuối cùng là $\Delta T_\infty = \qty{1}{W/m^2}/\qty{3.78}{W/(m^2 K)} = \qty{0.265}{K}$. Với $\tau = \qty{2.46}{yr}$, sau 1 năm $\Delta T = \qty{0.265}{K} \times (1 - e^{-1/2{,}46}) = \qty{0.265}{K} \times 0{,}334 = \qty{0.0885}{K}$. Sau 5 năm $\Delta T = \qty{0.265}{K} \times (1 - e^{-5/2{,}46}) = \qty{0.265}{K} \times 0{,}869 = \qty{0.230}{K}$.

*Kiểm tra.* Sau 1 năm độ nóng lên nhỏ hơn $\qty{0.108}{K}$ của tốc độ ban đầu, vì phần phát ra đã tăng. Sau 5 năm, tức hai lần thời gian hồi phục, khoảng chênh đã khép lại 87 phần trăm.
:::

Thời gian hồi phục tăng theo độ sâu của lớp. Một cái ao sâu $\qty{2}{m}$ ổn định trong vài tuần, còn lớp xáo trộn thì trong vài năm. Đại dương sâu, nơi hấp thụ nhiệt qua nhiều thế kỉ, làm Trái Đất thật còn chậm hơn nữa. Mô hình một lớp cũng lấy $\lambda_\mathrm{c}$ của vật đen. Trái Đất thật phát ra ít hơn thế cho mỗi kelvin, vì không khí ấm chứa nhiều hơi nước hơn, và điều đó làm $\tau$ dài thêm. Chương 3 theo dõi cả hai hiệu ứng.

## Sự mất cân bằng ngày nay

Bản ghi CERES của @sec:ebl-albedo đo cả hai vế của cân bằng từ vũ trụ, từng tháng một.

::: definition def:ebl-imbalance (Mất cân bằng năng lượng của Trái Đất)
**Mất cân bằng năng lượng của Trái Đất** $F_\text{net}$ là ánh nắng mà cả Trái Đất hấp thụ trừ đi hồng ngoại nó phát ra vũ trụ, tính trên mỗi mét vuông bề mặt và trong một năm trở lên. Khi $F_\text{net} > 0$, Trái Đất nhận thêm năng lượng.
:::

Trong giai đoạn 2001 tới 2022, giá trị trung bình là $\qty{1.05}{W/m^2}$, và năm nào cũng trên không (@fig:ebl-ex-years). @fig:ebl-imbalance cho thấy từng tháng. Các tháng dao động khoảng $\qty{10}{W/m^2}$ về mỗi phía theo mùa. Trung bình trên mỗi 12 tháng loại bỏ được các mùa. Nó đi từ $\qty{0.16}{W/m^2}$ trong năm kết thúc vào tháng 9 năm 2002 tới $\qty{2.19}{W/m^2}$ trong năm kết thúc vào tháng 7 năm 2023. Trung bình của 2012 tới 2022, $\qty{1.33}{W/m^2}$, lớn hơn của 2001 tới 2011, $\qty{0.77}{W/m^2}$.

::: figure fig:ebl-imbalance {fig=b2-02-imbalance width=1}
Thông lượng thực đi vào Trái Đất ở đỉnh khí quyển, bằng ánh nắng đi vào trừ ánh nắng và hồng ngoại đi ra, theo CERES từ tháng 3 năm 2000 tới tháng 10 năm 2023 [@loeb2018]. Đồ thị trên cho từng tháng. Đồ thị dưới cho trung bình trên 12 tháng kết thúc ở mỗi tháng, với thang đo lớn hơn. Các đường nét đứt đánh dấu trung bình của 2001 tới 2022, $\qty{1.05}{W/m^2}$.
:::

Các bức xạ kế của CERES thấy rõ những thay đổi của $F_\text{net}$, nhưng không đo tốt độ lớn của nó. Bản ghi gắn giá trị trung bình của mình với nhiệt lượng mà đại dương tích trữ, do các phao đo khi chúng lặn xuống và nổi lên [@ceres2026dqs]. Vì vậy độ lớn của khoảng chênh, khoảng $\qty{1}{W/m^2}$, đến từ đại dương, còn sự thay đổi của nó từ tháng này sang tháng khác đến từ CERES.

## Nhiệt đi đâu

Von Schuckmann và các đồng nghiệp đã cộng nhiệt lượng tích trữ trong đại dương, đất liền, băng và không khí [@vonschuckmann2023]. Từ 1971 tới 2020, Trái Đất nhận thêm $\qty{381}{ZJ}$, với sai số $\qty{61}{ZJ}$. Một zettajun bằng $\qty{1e21}{J}$. Chia cho diện tích bề mặt $\qty{5.10e14}{m^2}$ và 50 năm, ta được mức mất cân bằng $\qty{0.47}{W/m^2}$. Bài báo cho $\qty{0.48}{W/m^2}$, với sai số $\qty{0.1}{W/m^2}$. Cho giai đoạn 2006 tới 2020, họ tìm được $\qty{0.76}{W/m^2}$, gần với bản ghi CERES hơn. @fig:ebl-heat-store cho thấy nhiệt đã đi đâu.

::: figure fig:ebl-heat-store {fig=b2-02-heat-store width=0.85}
Năng lượng Trái Đất nhận thêm từ 1971 tới 2020 đã đi đâu, tổng cộng $\qty{381}{ZJ}$, theo các tỉ phần của von Schuckmann và các đồng nghiệp [@vonschuckmann2023]. Đại dương nhận 89 phần trăm, đất liền 6 phần trăm, việc làm tan băng 4 phần trăm và không khí 1 phần trăm.
:::

Đại dương nhận $0{,}89 \times \qty{381}{ZJ} = \qty{339}{ZJ}$. Không khí chỉ nhận 1 phần trăm, $\qty{3.8}{ZJ}$. Thế nhưng phần nhỏ đó làm cả bầu không khí nóng thêm $\qty{3.8e21}{J}/(\qty{5.1e18}{kg} \times \qty{1004}{J/(kg K)}) = \qty{0.74}{K}$. Đại dương, với $\qty{1.4e21}{kg}$ nước [@williams2024earth], nóng lên ít hơn nhiều cho mỗi jun. Vì thế nhiệt kế trong không khí cho thấy sự nóng lên trước, trong khi đại dương tích trữ gần như toàn bộ.

::: check chk:ebl-imbalance
1. Tìm nhiệt dung của khí hậu cho một lớp xáo trộn sâu $\qty{50}{m}$.
2. Tìm thời gian hồi phục của lớp đó với $\lambda_\mathrm{c} = \qty{3.78}{W/(m^2 K)}$, tính bằng năm.
3. Một hành tinh không có đại dương, và chỉ có không khí tích trữ nhiệt, $\qty{1.0e7}{J/(m^2 K)}$. Tìm thời gian hồi phục của nó, tính bằng ngày.
4. Từ @fig:ebl-imbalance, cho biết Trái Đất nhận thêm hay mất năng lượng trong năm kết thúc vào tháng 7 năm 2023, và với tốc độ bao nhiêu.
:::
