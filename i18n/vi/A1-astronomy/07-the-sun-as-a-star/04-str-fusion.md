---
title: Nhiệt hạch trong lõi
source: content/A1-astronomy/07-the-sun-as-a-star/04-str-fusion.md
source_hash: da39484c
translator: agent:m1ch08
reviewed_by: ""
---

Ý tưởng của Eddington đòi hỏi hai proton phải chạm vào nhau, mà proton lại đẩy nhau. Vậy nhiệt hạch xảy ra bằng cách nào, và vì sao nó diễn ra chậm đến mức kéo dài được hàng tỉ năm? Mục này đi theo các phản ứng trong lõi, cân phần đi vào với phần đi ra, và tìm xem nhiên liệu dùng được bao lâu.

## Bức tường điện tích

Hai proton đẩy nhau bằng lực Coulomb. Muốn kết hợp, chúng phải đến gần nhau trong khoảng $\qty{2}{fm}$, nơi lực hạt nhân mạnh chiếm ưu thế. Ở khoảng cách ấy, thế năng đẩy giữa chúng là
$$ U = \frac{\alpha \hbar c}{r} , $$ {#eq:str-coulomb-barrier}
vì $e^2/(4\pi\varepsilon_0) = \alpha \hbar c$. Với $r = \qty{2e-15}{m}$, ta được $U = \qty{1.15e-13}{J}$, tức $\qty{0.72}{MeV}$. Proton trong lõi có năng lượng nhỏ hơn thế rất nhiều. Ở nhiệt độ tâm $\qty{1.56e7}{K}$, mà @sec:str-interior sẽ tìm ra, năng lượng điển hình là $k_\mathrm{B} T = \const{k_B} \times \qty{1.56e7}{K} = \qty{2.15e-16}{J}$, tức $\qty{1.34}{keV}$, nên bức tường cao gấp khoảng 530 lần.

Có một số ít proton nhanh hơn proton điển hình nhiều, nhưng vẫn còn xa mới đủ. Trong chất khí, tỉ lệ hạt có năng lượng lớn hơn $U$ giảm gần đúng theo $e^{-U/k_\mathrm{B}T}$, và với $U/k_\mathrm{B}T = 530$, tỉ lệ này vào khoảng $10^{-230}$. Mặt Trời chứa khoảng $10^{57}$ proton, nên theo cách tính này, không có lấy một proton nào leo qua được bức tường.

Vật lí lượng tử mở ra lối đi xuyên qua bức tường. Năm 1928, George Gamow chỉ ra rằng hạt có thể đi xuyên qua rào thế ngay cả khi nó không đủ năng lượng để leo lên đỉnh [@gamow1928]. Hiện tượng xuyên hầm này giải thích sự phân rã alpha của các hạt nhân nặng. Xác suất xuyên hầm giảm rất nhanh khi rào cao hơn và rộng hơn, nhưng không bằng không. Năm 1929, Robert Atkinson và Fritz Houtermans áp dụng ý tưởng này cho proton trong các ngôi sao [@atkinson1929]. Phần lớn phản ứng nhiệt hạch đến từ những proton có năng lượng gần $\qty{6}{keV}$. Chúng nằm giữa đám đông proton chậm, ít khi xuyên hầm được, và nhóm nhỏ proton nhanh [@carroll2007]. Dù vậy, mỗi lần nhiệt hạch vẫn là chuyện hiếm, và Mặt Trời cháy chậm.

## Chuỗi proton-proton

Năm 1938, Hans Bethe và Charles Critchfield tìm ra bước đầu tiên [@bethe1938], và năm 1939 Bethe lần theo phần còn lại của chuỗi [@bethe1939]. Trong Mặt Trời, phần lớn heli được tạo ra qua ba phản ứng, gọi là **chuỗi proton-proton**, @fig:str-pp-chain:
$$ \begin{aligned} {}^{1}\mathrm{H} + {}^{1}\mathrm{H} &\to {}^{2}\mathrm{H} + \mathrm{e}^+ + \nu_\mathrm{e} , \\ {}^{2}\mathrm{H} + {}^{1}\mathrm{H} &\to {}^{3}\mathrm{He} + \gamma , \\ {}^{3}\mathrm{He} + {}^{3}\mathrm{He} &\to {}^{4}\mathrm{He} + {}^{1}\mathrm{H} + {}^{1}\mathrm{H} . \end{aligned} $$
Cứ mỗi lần bước thứ ba xảy ra thì hai bước đầu xảy ra hai lần. Tính chung, bốn proton trở thành một hạt nhân heli, hai positron $\mathrm{e}^+$, hai neutrino $\nu_\mathrm{e}$ và tia gamma.

::: figure fig:str-pp-chain {fig=a1-07-pp-chain width=1 interactive=str-pp-chain}
Chuỗi proton-proton. Hình tròn đỏ là proton, hình tròn xám là neutron. Hai proton kết hợp thành deuteron, trong đó một proton biến thành neutron và phát ra positron cùng neutrino. Thêm proton thứ ba thì được heli-3. Hai hạt nhân heli-3 tạo thành một hạt nhân heli-4 và trả lại hai proton. Với mỗi hạt nhân heli, hai bước đầu xảy ra hai lần.
:::

Bước đầu tiên là nút thắt cổ chai. Trong lúc hai proton chạm nhau, một trong hai phải biến thành neutron, và chỉ lực yếu làm được việc đó. Lần chạm diễn ra quá ngắn, nên điều này hầu như không bao giờ kịp xảy ra. Trung bình, mỗi proton trong lõi Mặt Trời phải chờ hàng tỉ năm mới đến lượt [@carroll2007]. Deuteron sinh ra bắt thêm một proton chỉ sau vài giây, và phần còn lại của chuỗi tiếp diễn. Chính bước đầu chậm chạp này khiến Mặt Trời sáng đều đặn suốt hàng tỉ năm mà không nổ tung.

Chuỗi còn có hai nhánh phụ. Heli-3 cũng có thể kết hợp với hạt nhân heli-4 để tạo thành berili-7. Sau đó berili-7 bắt một electron, hoặc hiếm hơn là bắt một proton, và cả hai đường đều kết thúc bằng hai hạt nhân heli-4. Trong Mặt Trời, các nhánh này tạo ra ít hạt nhân, nhưng neutrino của chúng có năng lượng cao hơn. @sec:str-interior dùng các neutrino ấy để nhìn vào lõi.

## Bốn proton và một hạt nhân heli

Năng lượng từ đâu ra? Hạt nhân heli nhẹ hơn bốn proton đã tạo nên nó. Theo khối lượng CODATA tính bằng đơn vị khối lượng nguyên tử, $m_\mathrm{p} = \qty{1.0072765}{u}$, còn hạt nhân heli-4 có $m_\alpha = \qty{4.0015062}{u}$ [@mohr2025]. Khối lượng mất đi là $\Delta m = 4 m_\mathrm{p} - m_\alpha = \qty{0.027600}{u}$, và tính theo phần của khối lượng ban đầu thì
$$ \frac{\Delta m}{4 m_\mathrm{p}} = \frac{4 m_\mathrm{p} - m_\alpha}{4 m_\mathrm{p}} = 0.00685 . $$ {#eq:str-mass-defect}
Như vậy 0,7 phần trăm khối lượng các proton biến thành năng lượng, @fig:str-mass-bar. Một đơn vị khối lượng nguyên tử ứng với $\qty{931.494}{MeV}$, nên $\Delta m\, c^2 = \qty{25.71}{MeV}$.

::: figure fig:str-mass-bar {fig=a1-07-mass-bar width=0.8}
Khối lượng của bốn proton so với khối lượng của một hạt nhân heli-4, tính bằng đơn vị khối lượng nguyên tử [@mohr2025]. Hạt nhân heli nhẹ hơn $\qty{0.0276}{u}$, tức 0,7 phần trăm khối lượng. Trên những thanh dài cỡ này, phần chênh lệch nhỏ đến mức không thấy được. Bên phải chỉ vẽ phần đầu của hai thanh, từ $\qty{3.98}{u}$ đến $\qty{4.04}{u}$, phóng to khoảng chín mươi lần.
:::

Hai positron góp thêm chút ít. Mỗi positron sớm gặp một electron trong chất khí, và cặp hạt này biến thành tia gamma. Nếu tính cả hai electron ấy vào cùng các proton, thì toàn bộ năng lượng bằng khối lượng bốn nguyên tử hiđrô trừ đi khối lượng một nguyên tử heli. Đó là $\qty{26.73}{MeV}$ cho mỗi hạt nhân heli, tức 0,71 phần trăm khối lượng, đúng con số ở @sec:str-energy-source. Neutrino rời Mặt Trời ngay lập tức và mang theo khoảng 2 phần trăm năng lượng ấy, trong khi phần còn lại làm nóng lõi.

::: example ex:str-mass-loss (Khối lượng Mặt Trời mất đi)
Mặt Trời phát ra $L_\odot = \qty{3.828e26}{W}$. Mỗi giây nó biến bao nhiêu khối lượng thành năng lượng, và đốt bao nhiêu hiđrô? Lấy năng lượng bằng 0,71 phần trăm khối lượng hiđrô.

Theo $E = mc^2$, khối lượng mất đi mỗi giây là
$$ \frac{L_\odot}{c^2} = \frac{\qty{3.828e26}{W}}{(\const{c})^2} = \qty{4.26e9}{kg/s} , $$
tức hơn bốn triệu tấn mỗi giây. Lượng này bằng 0,71 phần trăm lượng hiđrô bị đốt, nên Mặt Trời đốt $\qty{4.26e9}{kg/s} / 0.0071 = \qty{6.0e11}{kg/s}$, cỡ 600 triệu tấn hiđrô mỗi giây. Trong $\qty{4.57e9}{yr}$, tức $\qty{1.44e17}{s}$, Mặt Trời đã mất $\qty{6.1e26}{kg}$, chỉ bằng 0,03 phần trăm khối lượng.
:::

Với tốc độ này, trong suốt đời mình Mặt Trời đã đốt $\qty{6.0e11}{kg/s} \times \qty{1.44e17}{s} = \qty{8.6e28}{kg}$ hiđrô, bằng 4,3 phần trăm khối lượng. Đó chính là con số 4,4 phần trăm ở @sec:str-energy-source, đúng như phải thế.

## Mặt Trời còn sáng được bao lâu

Mặt Trời không thể đốt hết hiđrô. Nhiệt hạch cần nhiệt độ và khối lượng riêng cao của lõi, mà khí ở các lớp ngoài không bao giờ xuống tới đó. Theo các mô hình, giai đoạn hiện nay của Mặt Trời kết thúc khi khoảng một phần mười khối lượng đã biến thành heli [@carroll2007]. Khoảng thời gian ngôi sao đốt hiđrô trong lõi gọi là **thời gian sống trên dãy chính**, và Chương 8 cho biết cái tên ấy từ đâu mà có.

::: example ex:str-lifetime (Thời gian sống của Mặt Trời)
Giả sử Mặt Trời biến một phần mười khối lượng thành heli, và 0,71 phần trăm khối lượng ấy chuyển thành năng lượng. Với công suất hiện nay, Mặt Trời sáng được bao lâu?

Năng lượng là $E = 0.1 \times 0.0071 \times M_\odot c^2 = 0.1 \times 0.0071 \times \qty{1.988e30}{kg} \times (\const{c})^2 = \qty{1.27e44}{J}$. Với tốc độ $L_\odot$, năng lượng này kéo dài
$$ t = \frac{E}{L_\odot} = \frac{\qty{1.27e44}{J}}{\qty{3.828e26}{W}} = \qty{3.3e17}{s} , $$
tức $\qty{1.05e10}{yr}$. Mặt Trời đã $\qty{4.57e9}{yr}$ tuổi, nên nó chưa đi hết nửa chặng đường, chỉ còn thiếu một chút.
:::

Mười tỉ năm dài hơn rất nhiều so với những gì than hay hấp dẫn có thể cho, và khớp với tuổi của đá. Các ngôi sao khác cũng theo cùng quy luật: thời gian sống tỉ lệ với nhiên liệu chia cho công suất, tức $M/L$. Ngôi sao nặng gấp 10 lần Mặt Trời và sáng gấp 5000 lần chỉ sống được $10/5000$ của mười tỉ năm, khoảng 20 triệu năm. Ngôi sao nhỏ nặng 0,2 lần Mặt Trời có độ trưng chỉ bằng 0,005 lần độ trưng Mặt Trời, nên sống được hàng trăm tỉ năm. Thời gian ấy dài hơn tuổi vũ trụ rất nhiều.

## Chu trình CNO

Năm 1939, Bethe tìm ra cách thứ hai để tạo heli [@bethe1939]. Trong **chu trình CNO**, hạt nhân cacbon-12 lần lượt bắt bốn proton, xen giữa là hai lần phân rã beta. Cuối cùng nó phát ra một hạt nhân heli-4 và trở lại thành cacbon-12, @fig:str-cno. Cacbon, nitơ và ôxi cùng tham gia, nhưng không nguyên tố nào bị tiêu hao. Phản ứng tổng cộng và năng lượng tỏa ra giống như ở chuỗi proton-proton: bốn proton thành một hạt nhân heli.

::: figure fig:str-cno {fig=a1-07-cno width=0.8}
Chu trình CNO. Hạt nhân cacbon-12 bắt một proton và trở thành nitơ-13, rồi nitơ-13 phân rã thành cacbon-13. Hai lần bắt proton tiếp theo cho nitơ-14 và ôxi-15, rồi ôxi-15 phân rã thành nitơ-15. Proton cuối cùng cho cacbon-12 và một hạt nhân heli-4. Bước nitơ-14 bắt proton là bước chậm nhất. Cacbon tô màu đỏ, nitơ và ôxi màu xám.
:::

Vì sao Mặt Trời dùng chuỗi mà không dùng chu trình? Trong chu trình, proton phải xuyên hầm vào hạt nhân có điện tích 6 hoặc 7, qua bức tường cao gấp sáu hoặc bảy lần. Vì thế chu trình CNO cần lõi nóng hơn, và phụ thuộc vào nhiệt độ mạnh hơn nhiều. Ở gần nhiệt độ lõi Mặt Trời, tốc độ của chuỗi proton-proton tăng theo khoảng $T^4$, còn của chu trình CNO tăng theo khoảng $T^{20}$ [@carroll2007]. Trong Mặt Trời, chu trình CNO chỉ cho khoảng 1 phần trăm công suất, và năm 2020 thí nghiệm Borexino đã thấy được neutrino của nó [@borexino2020]. Ở những ngôi sao nặng hơn khoảng 1,3 lần Mặt Trời, lõi nóng hơn, và chu trình CNO cho phần lớn công suất.

::: check chk:str-fusion
1. Vì sao ở cùng một khoảng cách, rào Coulomb giữa proton và hạt nhân cacbon cao gấp sáu lần rào giữa hai proton?
2. Bước nào quyết định nhịp độ của chuỗi proton-proton, và lực nào tác dụng trong bước đó?
3. Cần bao nhiêu proton để tạo một hạt nhân heli, và có bao nhiêu neutrino thoát ra?
4. Bốn proton có khối lượng $\qty{4.0291}{u}$. Khi chúng trở thành hạt nhân heli $\qty{4.0015}{u}$, bao nhiêu phần khối lượng đó biến thành năng lượng?
5. Một ngôi sao nặng gấp đôi Mặt Trời và sáng gấp 16 lần. Nó ở trên dãy chính bao lâu?
:::
