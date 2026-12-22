---
title: Hằng số mặt trời
source: content/A1-astronomy/07-the-sun-as-a-star/01-str-solar-constant.md
source_hash: 97f6ec40
translator: agent:m1ch08
reviewed_by: ""
---

Trưa một ngày hè trời quang, đưa bàn tay ra nắng là bạn cảm nhận được công suất của Mặt Trời. Lúc đó mỗi mét vuông mặt đất quay thẳng về phía Mặt Trời nhận khoảng $\qty{1000}{W}$, và đó là sau khi không khí đã lấy bớt một phần. Ở phía trên không khí, tại khoảng cách trung bình của Trái Đất, mét vuông ấy nhận $\qty{1361}{W}$. Con số này được đo chính xác đến vài phần mười nghìn, và mọi điều ta biết về Mặt Trời như một ngôi sao đều bắt đầu từ nó. Người ta đã đo nó như thế nào, nó thay đổi bao nhiêu, và từ nó làm sao tìm ra công suất của cả Mặt Trời?

## Ánh sáng Mặt Trời phía trên không khí

Năm 1838, Claude Pouillet ở Paris đo công suất ánh sáng Mặt Trời bằng trực xạ kế. Đó là hộp nước dẹt có mặt bôi đen quay về phía Mặt Trời. Ông đo xem nước ấm lên nhanh đến đâu, rồi từ khối lượng và nhiệt dung của nước tính ra công suất mà mặt hộp hấp thụ. Không khí giữa Mặt Trời và hộp hấp thụ và tán xạ một phần ánh sáng, Mặt Trời càng thấp thì phần ấy càng lớn. Pouillet đo khi Mặt Trời ở nhiều độ cao khác nhau rồi suy ngược ra ánh sáng phía trên không khí. Giá trị ông tìm được, khoảng $\qty{1230}{W/m^2}$, thấp hơn giá trị ngày nay 10 phần trăm [@dufresne2008].

Đây cũng là phương pháp của bài thực hành bầu trời tối ở Chương 4. Theo @eq:tel-extinction, mỗi khối khí quyển làm chùm sáng mờ đi một số cấp sao cố định. Vì vậy các phép đo ở nhiều khối khí quyển nằm trên một đường thẳng. Kéo dài đường thẳng ấy về khối khí quyển bằng không, ta được thông lượng phía trên không khí. Nhưng phương pháp này có hai điểm yếu. Không khí thay đổi trong ngày, chủ yếu do hơi nước, và khi đó đường không còn thẳng. Ngoài ra, tia tử ngoại dưới khoảng $\qty{300}{nm}$ và một phần tia hồng ngoại không bao giờ xuống tới mặt đất, nên không phép đo nào ở dưới đó thấy được chúng. Suốt một thế kỉ, các nhà thiên văn đo Mặt Trời từ núi cao và sa mạc khô, và kết quả của họ lệch nhau vài phần trăm. Lối ra là lên hẳn phía trên không khí.

## Bức xạ kế trong không gian

Từ năm 1978, các vệ tinh ở phía trên không khí đã đo ánh sáng Mặt Trời không gián đoạn. Làm sao đo được thông lượng chính xác đến một phần mười nghìn? Các bức xạ kế tốt nhất so sánh sự đốt nóng do ánh sáng Mặt Trời với sự đốt nóng bằng điện, mà công suất điện thì đo được bằng oát chính xác đến một phần triệu.

::: experiment xp:str-tim (Thiết bị theo dõi tổng độ rọi)
Thiết bị theo dõi tổng độ rọi (Total Irradiance Monitor, TIM) bay trên vệ tinh SORCE từ năm 2003 đến năm 2020. Từ năm 2018, một bản sao của nó bay trên Trạm Vũ trụ Quốc tế với tên TSIS-1 [@kopp2005; @kopp2021]. TIM có bốn bức xạ kế, và trong mỗi chiếc, ánh sáng Mặt Trời đi qua lỗ chính xác, tức lỗ tròn khoảng $\qty{0.5}{cm^2}$ có diện tích được đo trong phòng thí nghiệm [@butler2008]. Sau lỗ, ánh sáng rơi vào hốc, là hình nón có mặt trong phủ lớp đen kim loại bằng niken và phốtpho, @fig:str-tim. Thành nón phản xạ dưới 1 phần trăm ánh sáng, và hình nón lại hắt phần lớn chỗ đó trở lại thành. Vì vậy hốc hấp thụ gần như toàn bộ ánh sáng. Bộ đốt nóng gắn trên nón giữ cho nhiệt độ nón không đổi. Cửa chắn phía trước liên tục mở ra rồi đóng lại. Khi cửa mở, ánh sáng Mặt Trời làm nón ấm lên, nên bộ đốt nóng chỉ cần ít công suất điện hơn để giữ nguyên nhiệt độ. Độ giảm $\Delta P$ của công suất điện bằng công suất ánh sáng Mặt Trời đi qua lỗ có diện tích $A$, nên thông lượng là $\Delta P/A$.
:::

::: figure fig:str-tim {fig=a1-07-tim width=0.8}
Bức xạ kế thay thế bằng điện, cắt dọc theo trục. Ánh sáng Mặt Trời đi qua cửa chắn và lỗ chính xác có diện tích $A$ đã biết, rồi rơi vào nón đen. Bộ đốt nóng giữ nón ở nhiệt độ cố định. Khi cửa chắn mở, công suất bộ đốt nóng giảm một lượng $\Delta P$ bằng công suất ánh sáng Mặt Trời, và thông lượng là $\Delta P/A$. Vẽ theo Thiết bị theo dõi tổng độ rọi [@kopp2005]; không theo tỉ lệ.
:::

TIM đem lại một bất ngờ. Ở lần cực tiểu Mặt Trời năm 2008, nó cho $\qty{1360.8}{W/m^2} \pm \qty{0.5}{W/m^2}$, thấp hơn giá trị khoảng $\qty{1365.4}{W/m^2}$ của các thiết bị trước đó [@kopp2011]. Chênh lệch 0,34 phần trăm này gấp chín lần độ bất định của TIM, nên hẳn là có chỗ sai. Các thử nghiệm trong phòng thí nghiệm, với tia laser và buồng chân không, đã tìm ra nguyên nhân. Ở các bức xạ kế cũ, lỗ chính xác nằm sâu bên trong, sau một lỗ mở rộng hơn ở phía trước. Ánh sáng lọt qua lỗ rộng, tán xạ trên thành rồi đi qua lỗ chính xác, và thế là cộng thêm vào số đọc. TIM đặt lỗ chính xác ngay ở phía trước, và số đọc của nó khớp với chuẩn trong phòng thí nghiệm [@kopp2011]. Từ đó, các bức xạ kế khác cũng dần tiến về giá trị của TIM.

## Gần năm mươi năm ánh sáng Mặt Trời

Không bức xạ kế nào hoạt động suốt từ năm 1978 đến nay. Mỗi chiếc chỉ bay vài năm và có thang đo riêng, nên bản ghi tổng độ rọi Mặt Trời là một chuỗi tổng hợp. Các thiết bị được nối với nhau ở những khoảng thời gian chúng cùng hoạt động. Mức chung của cả chuỗi được đặt bằng trung bình của các thiết bị, có trọng số theo độ bất định [@dudokdewit2017; @kopp2025tsi]. @fig:str-tsi cho thấy chuỗi tổng hợp từ năm 1978 đến năm 2025.

Thông lượng tăng giảm theo chu kì vết đen mười một năm. Trung bình năm là từ $\qty{1361.1}{W/m^2}$ đến $\qty{1361.4}{W/m^2}$ ở bốn lần cực tiểu 1986, 1996, 2008 và 2019. Ở bốn lần cực đại, nó là từ $\qty{1362.0}{W/m^2}$ đến $\qty{1362.4}{W/m^2}$, nên thay đổi khoảng $\qty{0.9}{W/m^2}$, tức 0,07 phần trăm. Như vậy Mặt Trời sáng nhất khi có nhiều vết đen nhất. Vết đen thì tối, nhưng các mảng sáng quanh nhóm vết đen còn bù lại nhiều hơn thế. Trong vài ngày, thông lượng thay đổi nhiều hơn. Khi một nhóm vết đen lớn đi qua đĩa Mặt Trời, thông lượng giảm tới vài phần mười phần trăm. Ngày thấp nhất trong bản ghi, ngày 29 tháng 10 năm 2003, cho $\qty{1358.3}{W/m^2}$, thấp hơn trung bình của năm quanh ngày đó $\qty{3.5}{W/m^2}$, tức 0,26 phần trăm.

Bản ghi đáng tin đến đâu? Các thanh sai số trong @fig:str-tsi là vài phần mười oát trên mét vuông trong những năm đầu, và dưới một phần mười sau năm 2003. Nhưng chúng chỉ cho độ tản mát từ ngày này sang ngày khác. Mức chung thì kém chắc chắn hơn. Năm 2008, chuỗi tổng hợp nằm cao hơn giá trị của TIM khoảng $\qty{0.5}{W/m^2}$. Một chuỗi tổng hợp khác, lập từ các thiết bị khác tại Đài Thiên văn Hoàng gia Bỉ, nằm cao hơn chuỗi này $\qty{1.6}{W/m^2}$ trong suốt giai đoạn từ năm 2003 đến năm 2025 [@dewitte2016]. Ta biết các thay đổi của Mặt Trời rõ hơn nhiều so với mức chung của nó.

::: figure fig:str-tsi {fig=a1-07-tsi width=1}
Tổng độ rọi Mặt Trời từ năm 1978 đến năm 2025, theo chuỗi tổng hợp Community-Consensus của mọi bức xạ kế trong không gian [@kopp2025tsi]. Đường mảnh màu xám: trung bình mỗi 27 ngày, tức một vòng quay của Mặt Trời. Đường đậm: trung bình năm. Điểm có thanh: một số giá trị trung bình 27 ngày, cứ bốn năm lấy một, kèm độ bất định từ ngày này sang ngày khác ($1\sigma$). Vòng tròn rỗng: ngày thấp nhất, ngày 29 tháng 10 năm 2003. Các chu kì vết đen được đánh số tại cực đại của số vết đen (nguồn: WDC-SILSO, Đài Thiên văn Hoàng gia Bỉ, Brussels) [@silso2026].
:::

## Hằng số mặt trời

Cần một con số đại diện cho công suất của ánh sáng Mặt Trời. Ta lấy thông lượng của toàn bộ ánh sáng Mặt Trời, đo phía trên không khí và quy về khoảng cách 1 au. Đó là tổng độ rọi Mặt Trời, và trung bình của nó qua một chu kì Mặt Trời là **hằng số mặt trời**,
$$ F_\oplus = \qty{1361}{W/m^2} , $$
giá trị mà Chương 4 đã dùng. IAU lấy $\qty{1361}{W/m^2}$ làm hằng số mặt trời danh định [@prsa2016]. Nhiều sách kí hiệu nó là $S$.

Cái tên này có từ trước khi các phép đo cho thấy nó thay đổi, và các thay đổi ấy cũng nhỏ. Qua một chu kì, công suất Mặt Trời phát ra thay đổi khoảng 0,1 phần trăm, và trong vài ngày thì thay đổi vài phần mười phần trăm. Thông lượng tới Trái Đất thay đổi nhiều hơn hẳn, vì một lí do khác: khoảng cách từ Trái Đất đến Mặt Trời thay đổi. Quỹ đạo có tâm sai 0,0167, nên khoảng cách đi từ 0,9833 au vào đầu tháng 1 đến 1,0167 au vào đầu tháng 7. Theo @eq:tel-inverse-square, thông lượng phía trên không khí khi đó đi từ $\qty{1361}{W/m^2} / 0.9833^2 = \qty{1408}{W/m^2}$ đến $\qty{1361}{W/m^2} / 1.0167^2 = \qty{1317}{W/m^2}$. Tức là $\pm 3.4$ phần trăm trong năm, gấp ba mươi lần thay đổi qua một chu kì. Vì thế hằng số mặt trời được cho ở 1 au.

## Độ trưng của Mặt Trời

Chỉ một phần rất nhỏ ánh sáng Mặt Trời đến được Trái Đất, vì Mặt Trời phát sáng ra mọi hướng. Để tính hết, ta vẽ mặt cầu bán kính $\qty{1}{au}$ quanh Mặt Trời, @fig:str-sphere. Mỗi giây, toàn bộ công suất của Mặt Trời đi qua mặt cầu này, và ánh sáng gần như như nhau tại mọi điểm trên đó. Vậy theo @eq:tel-luminosity, độ trưng của Mặt Trời bằng hằng số mặt trời nhân với diện tích mặt cầu:
$$ L_\odot = 4\pi\, (\qty{1}{au})^2 \, F_\oplus . $$ {#eq:str-luminosity}

::: figure fig:str-sphere {fig=a1-07-sphere width=0.8}
Mặt cầu bán kính 1 au quanh Mặt Trời. Mỗi mét vuông trên đó nhận hằng số mặt trời $F_\oplus$, và cả diện tích $4\pi\,(\qty{1}{au})^2$ mang độ trưng của Mặt Trời. Trái Đất nhận phần ánh sáng rơi lên đĩa của nó, có diện tích $\pi R_\oplus^2$. Không theo tỉ lệ.
:::

::: example ex:str-luminosity (Độ trưng của Mặt Trời từ hằng số mặt trời)
TIM cho $F_\oplus = \qty{1360.8}{W/m^2} \pm \qty{0.5}{W/m^2}$, và đơn vị thiên văn đúng bằng $\const{au}$. Tìm độ trưng của Mặt Trời kèm độ bất định, và phần độ trưng mà Trái Đất nhận được. Lấy bán kính trung bình của Trái Đất là $R_\oplus = \qty{6371}{km}$.

Diện tích mặt cầu là $4\pi \times (\const{au})^2 = \qty{2.8123e23}{m^2}$. Theo @eq:str-luminosity,
$$ L_\odot = \qty{2.8123e23}{m^2} \times \qty{1360.8}{W/m^2} = \qty{3.8270e26}{W} . $$
Đơn vị thiên văn là chính xác, nên sai số tương đối của $L_\odot$ bằng của $F_\oplus$, $0.5/1360.8 = 0.037$ phần trăm, và $L_\odot = \qty{3.8270e26}{W} \pm \qty{0.0014e26}{W}$.

Trái Đất nhận ánh sáng rơi lên đĩa của nó, $\pi R_\oplus^2 = \pi \times (\qty{6.371e6}{m})^2 = \qty{1.275e14}{m^2}$, nên nhận được $\qty{1.275e14}{m^2} \times \qty{1361}{W/m^2} = \qty{1.74e17}{W}$. Đó là $\qty{1.74e17}{W} / \qty{3.83e26}{W} = 4.5 \times 10^{-10}$ độ trưng, cỡ nửa phần tỉ.
:::

IAU lấy $L_\odot = \qty{3.828e26}{W}$ làm độ trưng danh định của Mặt Trời [@prsa2016], nằm trong độ bất định của ví dụ trên. Nhưng giá trị danh định là con số cố định, không phải phép đo tốt nhất ở thời điểm đó. Nó đóng vai trò đơn vị: ngôi sao có "2 độ trưng Mặt Trời" phát ra $\qty{7.656e26}{W}$. Con số ấy không đổi khi một bức xạ kế mới cho thông lượng hơi khác. Năm 2015, IAU đã cố định năm giá trị như vậy.

| Giá trị danh định | Kí hiệu | Giá trị |
| --- | --- | --- |
| bán kính của Mặt Trời | $R_\odot$ | $\qty{6.957e8}{m}$ |
| tổng độ rọi Mặt Trời | $F_\oplus$ | $\qty{1361}{W/m^2}$ |
| độ trưng của Mặt Trời | $L_\odot$ | $\qty{3.828e26}{W}$ |
| nhiệt độ hiệu dụng của Mặt Trời | $T_\mathrm{eff}$ | $\qty{5772}{K}$ |
| tham số khối lượng của Mặt Trời | $GM_\odot$ | $\qty{1.3271244e20}{m^3/s^2}$ |

Mục sau giải thích bán kính, nhiệt độ và tham số khối lượng.

## Công suất yếu so với khối lượng

Độ trưng thì khổng lồ, nhưng Mặt Trời cũng vậy. Nó có phải là nguồn mãnh liệt không? Chia cho khối lượng, ta thấy mỗi kilôgam phát ra
$$ \frac{L_\odot}{M_\odot} = \frac{\qty{3.828e26}{W}}{\qty{1.988e30}{kg}} = \qty{1.9e-4}{W/kg} . $$
Một người ngồi nghỉ tạo ra khoảng $\qty{100}{W}$ từ $\qty{70}{kg}$, tức $\qty{1.4}{W/kg}$, gấp bảy nghìn lần trên mỗi kilôgam. Ngay cả đống phân ủ cũng tỏa nhiều nhiệt hơn Mặt Trời nếu tính theo khối lượng. Vậy Mặt Trời sáng rực chỉ vì nó chứa rất nhiều khối lượng. Nó không cần nguồn mãnh liệt trong từng kilôgam, nhưng cần một nguồn bền lâu. @sec:str-energy-source hỏi mỗi loại nguồn có thể kéo dài bao lâu.

::: check chk:str-solar-constant
1. Vì sao không phép đo nào ở mặt đất cho được hằng số mặt trời chính xác đến 0,1 phần trăm, dù dụng cụ tốt đến đâu?
2. Trong một bức xạ kế, công suất bộ đốt nóng giảm $\qty{68.0}{mW}$ khi cửa chắn mở, và lỗ có diện tích $\qty{0.500}{cm^2}$. Tìm thông lượng.
3. Các bức xạ kế cũ đọc được $\qty{1365.4}{W/m^2}$. Chúng cho độ trưng của Mặt Trời bằng bao nhiêu?
4. Ngày 4 tháng 1, Trái Đất cách Mặt Trời 0,9833 au. Khi đó nó nhận nhiều hay ít ánh sáng Mặt Trời hơn ngày 4 tháng 7, và chênh nhau bao nhiêu phần?
5. Sao Hỏa cách Mặt Trời 1,524 au. Một nhà thiên văn trên Sao Hỏa sẽ tìm được độ trưng của Mặt Trời bằng bao nhiêu, và vì sao?
:::
