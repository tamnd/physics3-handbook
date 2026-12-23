---
title: Độ dài ngày
source: content/M1-mechanics/09-angular-momentum/06-length-of-the-day.md
source_hash: "71e8b963"
translator: agent:m1ch09
reviewed_by: ""
---

Trong nhiều thế kỉ, người ta chỉnh đồng hồ theo chuyển động quay của Trái Đất. Ngày nay đồng hồ đã chính xác hơn, và chúng cho thấy Trái Đất quay không đều. Các kính thiên văn vô tuyến và vệ tinh đo chuyển động quay của nó so với các quasar ở rất xa, và Dịch vụ Quốc tế về Chuyển động quay của Trái Đất và các Hệ quy chiếu (IERS) công bố kết quả cho từng ngày kể từ năm 1962 [@iers-eop20c04]. **Độ dài ngày** là thời gian Trái Đất quay một vòng so với Mặt Trời. Nó bằng $\qty{86400}{s}$ cộng thêm vài mili giây, và phần dư này thay đổi từ tuần này sang tuần khác và từ thập kỉ này sang thập kỉ khác. @fig:lod-record cho thấy chuỗi số liệu. Mục này giải thích các thay đổi đó bằng định luật [[conservation-of-angular-momentum]] của Trái Đất, không khí của nó và Mặt Trăng.

::: figure fig:lod-record {fig=m1-09-lod-record width=1}
Độ dài ngày (LOD) trừ đi $\qty{86400}{s}$, từ năm 1962 đến năm 2026, theo chuỗi EOP 20 C04 của IERS [@iers-eop20c04]. Đường mảnh màu xám cho thấy cứ năm ngày một giá trị. Đường đậm là giá trị trung bình trên 12 tháng: nó đạt đỉnh $\qty{3.1}{ms}$ vào năm 1972 và giảm xuống $\qty{-0.3}{ms}$ vào năm 2022. Đường nét đứt là đường thẳng khớp nhất với tất cả các ngày. Nó giảm $\qty{4.2}{ms}$ mỗi thế kỉ.
:::

## Không khí và Trái Đất rắn

Trái Đất rắn, các đại dương và không khí tạo thành một hệ. Trong một năm, Mặt Trời và Mặt Trăng tác dụng lên hệ này gần như không có mômen lực nào đối với trục quay, nên [[angular-momentum]] toàn phần của hệ đối với trục không đổi. Không khí có mômen động lượng riêng của nó khi chuyển động so với mặt đất. Gió thổi về phía đông đi quanh trục nhanh hơn mặt đất bên dưới. Khi các luồng gió này mạnh lên, không khí lấy mômen động lượng từ Trái Đất rắn, qua ma sát với mặt đất và qua áp lực lên sườn núi. Khi đó Trái Đất rắn quay chậm lại, và ngày dài ra.

Trái Đất rắn có [[spin-angular-momentum]] $L_\mathrm{E} = I_\mathrm{E}\omega = 2\pi I_\mathrm{E}/T$. Nếu $I_\mathrm{E}$ không đổi, một thay đổi nhỏ của $L_\mathrm{E}$ cho $\Delta L_\mathrm{E}/L_\mathrm{E} = -\Delta T/T$. Không khí nhận được phần mà Trái Đất rắn mất đi, $\Delta L_\mathrm{atm} = -\Delta L_\mathrm{E}$, nên
$$ \frac{\Delta T}{T} = \frac{\Delta L_\mathrm{atm}}{L_\mathrm{E}} . $$ {#eq:lod-atmosphere}

::: example ex:wind-lod (Gió mạnh hơn và ngày dài hơn)
Áp suất trung bình của không khí ở mặt đất gần bằng một atmosphere tiêu chuẩn, $p_\mathrm{atm} = \const[2]{atm}$. [Gió trung bình]{.idx key="gió!và độ dài ngày"} về phía đông nhanh lên thêm $\Delta u = \qty{1.0}{m/s}$ ở mọi nơi. Tìm mômen động lượng mà không khí nhận được và độ biến thiên của độ dài ngày. Dùng $L_\mathrm{E} = \qty{5.86e33}{kg m^2/s}$ từ @ex:earth-spin-l, $R_\mathrm{E} = \const{R_E_mean}$ và $g = \const[3]{g_n}$.

*Ước lượng.* Không khí có khối lượng $\qty{5e18}{kg}$ chuyển động nhanh thêm $\qty{1}{m/s}$ ở khoảng cách chừng $\qty{5e6}{m}$ từ trục, nên không khí nhận thêm khoảng $\qty{2.5e25}{kg m^2/s}$, bằng khoảng $4\times10^{-9}$ của $L_\mathrm{E}$.

*Lời giải.* Trọng lượng của không khí bằng áp suất nhân với diện tích mặt đất, nên khối lượng của nó là
$$ M = \frac{4\pi R_\mathrm{E}^2\,p_\mathrm{atm}}{g} = \frac{4\pi\times(\const{R_E_mean})^2\times\const[2]{atm}}{\const[3]{g_n}} = \qty{5.27e18}{kg} . $$
Trên một mặt cầu, khoảng cách trung bình đến trục của một lớp mỏng đồng đều là $\pi R_\mathrm{E}/4$. Vậy
$$ \Delta L_\mathrm{atm} = M\,\Delta u\,\frac{\pi R_\mathrm{E}}{4} = \qty{5.27e18}{kg}\times\qty{1.0}{m/s}\times\frac{\pi\times\const{R_E_mean}}{4} = \qty{2.64e25}{kg m^2/s} . $$
@eq:lod-atmosphere với $T = \qty{86164}{s}$ cho
$$ \Delta T = T\,\frac{\Delta L_\mathrm{atm}}{L_\mathrm{E}} = \qty{86164}{s}\times\frac{\qty{2.64e25}{kg m^2/s}}{\qty{5.86e33}{kg m^2/s}} = \qty{3.9e-4}{s} . $$

*Kiểm tra.* Ngày dài thêm $\qty{0.39}{ms}$, khoảng một phần ba độ biến thiên từ tháng Bảy đến tháng Tư trong @fig:lod-seasonal. Một thay đổi của gió trung bình khoảng $\qty{3}{m/s}$ trong một năm là đủ cho toàn bộ độ biến thiên đó.
:::

@fig:lod-seasonal cho thấy năm trung bình của chuỗi số liệu. Ngày dài nhất vào đầu tháng Tư và ngắn nhất vào cuối tháng Bảy, với một đỉnh thứ hai nhỏ hơn vào tháng Mười Một. Từ tháng Bảy đến tháng Tư ngày dài thêm $\qty{1.17}{ms}$, nên theo @eq:lod-atmosphere không khí nhận thêm khoảng $\qty{8e25}{kg m^2/s}$. Phần lớn lượng này đến từ gió. Một phần nhỏ hơn đến từ thủy triều mà Mặt Trời gây ra trong Trái Đất rắn, làm thay đổi hình dạng của nó và do đó thay đổi $I_\mathrm{E}$. Mô hình thủy triều của IERS cho chúng một khoảng biến thiên chừng $\qty{0.35}{ms}$ trong năm trung bình, chủ yếu từ thủy triều chu kì nửa năm [@petit2010]. Các thủy triều này đạt đỉnh vào các ngày xuân phân và thu phân, không vào những ngày đỉnh của sóng, nên chúng chỉ góp khoảng $\qty{0.23}{ms}$ vào sự thay đổi từ cuối tháng Bảy đến đầu tháng Tư, bằng một phần năm của $\qty{1.17}{ms}$. Vậy gió cho khoảng bốn phần năm của sóng. Ngoài ra, lõi lỏng không theo kịp những thay đổi nhanh này. Chỉ lớp phủ và vỏ, với khoảng chín phần mười $I_\mathrm{E}$ [@gross2015], trao đổi mômen động lượng với không khí, nên lượng trao đổi thật nhỏ hơn khoảng một phần mười. Gió cũng thay đổi từ năm này sang năm khác. Trong một đợt [El Niño]{.idx} mạnh, gió về phía đông trên Thái Bình Dương mạnh lên. Khi đó ngày dài thêm vài phần mười mili giây trong vài tháng, như vào các năm 1983 và 2016 trong @fig:lod-record.

::: figure fig:lod-seasonal {fig=m1-09-lod-seasonal width=1}
Năm trung bình của độ dài ngày, từ năm 2000 đến năm 2025 [@iers-eop20c04]. Mỗi chấm là giá trị trung bình của một tháng trừ đi giá trị trung bình của 12 tháng xung quanh nó. Đường cong là đường khớp gồm một sóng chu kì một năm và một sóng chu kì nửa năm: nó đạt đỉnh $\qty{0.46}{ms}$ vào đầu tháng Tư và giảm xuống $\qty{-0.71}{ms}$ vào cuối tháng Bảy. Thang bên phải cho mômen động lượng mà không khí phải nhận, tính theo @eq:lod-atmosphere.
:::

## Thủy triều làm Trái Đất quay chậm lại

Mặt Trăng tạo ra hai chỗ phồng của nước trên Trái Đất, một chỗ hướng về Mặt Trăng và một chỗ ở phía đối diện. Trái Đất quay một vòng mỗi ngày, nhanh hơn nhiều so với Mặt Trăng đi quanh nó, và ma sát kéo các chỗ phồng đi trước đường nối đến Mặt Trăng, như @fig:tidal-braking cho thấy. Mặt Trăng kéo chỗ phồng gần mạnh hơn chỗ phồng xa, nên mômen lực của nó lên Trái Đất ngược chiều với chuyển động quay. Mômen lực này là nội lực của hệ Trái Đất và Mặt Trăng. Mômen động lượng mà chuyển động quay mất đi chuyển sang quỹ đạo của Mặt Trăng, và Mặt Trăng ra xa dần. Các xung laser phản xạ từ những tấm gương trên Mặt Trăng cho thấy nó ra xa $\qty{38.30}{mm}$ mỗi năm [@williams2016].

::: figure fig:tidal-braking {fig=m1-09-tidal-braking width=1}
Thủy triều hãm chuyển động quay, nhìn từ phía trên Bắc Cực và không theo tỉ lệ. Chuyển động quay của Trái Đất kéo các chỗ phồng của đại dương đi trước đường nối đến Mặt Trăng một góc $\delta$. Lực kéo của Mặt Trăng lên chỗ phồng gần mạnh hơn, nên mômen lực toàn phần lên Trái Đất ngược chiều với chuyển động quay. Chỗ phồng gần kéo Mặt Trăng hơi về phía trước dọc theo quỹ đạo, nên Mặt Trăng nhận thêm mômen động lượng và ra xa $\qty{3.8}{cm}$ mỗi năm.
:::

Nếu không có các nguyên nhân khác, [ma sát thủy triều]{.idx} sẽ làm ngày dài thêm khoảng $\qty{2.3}{ms}$ mỗi thế kỉ [@stephenson2016]. Các lần [nhật thực]{.idx} thời cổ kiểm tra con số này. Nếu ngày dài ra với tốc độ đều, sai số của một đồng hồ coi ngày là không đổi tăng theo bình phương của thời gian. Với $\qty{2}{ms}$ mỗi thế kỉ, sai số sau $\qty{2000}{yr}$ vào khoảng $\qty{4}{h}$. Nhật thực chỉ nhìn thấy được dọc theo một dải hẹp, nên nơi người ta đã nhìn thấy nó cho biết Trái Đất đã quay được bao xa. Các ghi chép từ năm 720 trước Công nguyên đến năm 2015 cho tốc độ trung bình chỉ $\qty{1.8}{ms}$ mỗi thế kỉ [@stephenson2016]. Các nhà địa vật lí giải thích phần lớn hiệu số, khoảng $\qty{-0.5}{ms}$ mỗi thế kỉ, bằng sự nâng lên của mặt đất từ khi các lớp băng của [kỉ băng hà]{.idx} cuối cùng tan đi. Điều này đưa khối lượng lại gần trục hơn, làm $I_\mathrm{E}$ nhỏ đi, và làm Trái Đất quay nhanh hơn. Chuỗi số liệu của @fig:lod-record giảm thay vì tăng, vì nó quá ngắn: @lab:length-of-day cho thấy lí do.
