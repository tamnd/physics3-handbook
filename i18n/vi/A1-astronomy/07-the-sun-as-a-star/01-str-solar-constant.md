---
title: Hằng số mặt trời
source: content/A1-astronomy/07-the-sun-as-a-star/01-str-solar-constant.md
source_hash: "18197971"
translator: agent:m1ch08
reviewed_by: ""
---

Giơ một bàn tay ra nắng vào buổi trưa một ngày hè quang đãng, bạn sẽ cảm thấy công suất của Mặt Trời. Khi đó một mét vuông mặt đất đặt vuông góc với Mặt Trời nhận khoảng $\qty{1000}{W}$, và không khí đã lấy đi một phần. Phía trên không khí, ở khoảng cách trung bình của Trái Đất, mét vuông đó nhận $\qty{1361}{W}$. Con số này, được đo chính xác đến vài phần mười nghìn, là điểm khởi đầu của mọi điều ta biết về Mặt Trời như một ngôi sao. Mục này kể con số đó được đo như thế nào, nó thay đổi bao nhiêu, và nó cho công suất của toàn bộ Mặt Trời ra sao.

## Ánh sáng Mặt Trời phía trên không khí

Năm 1838 Claude Pouillet ở Paris đo công suất của ánh sáng Mặt Trời bằng một trực xạ kế, một hộp nước dẹt có một mặt bôi đen hướng về phía Mặt Trời. Ông đo xem nước ấm lên nhanh đến đâu trong ánh nắng, và từ khối lượng và nhiệt dung của nó tìm ra công suất mà mặt hộp hấp thụ. Không khí giữa Mặt Trời và cái hộp hấp thụ và tán xạ một phần ánh sáng, và nhiều hơn khi Mặt Trời ở thấp. Pouillet đo khi Mặt Trời ở các độ cao khác nhau và tính ngược lại ánh sáng phía trên không khí. Giá trị của ông, khoảng $\qty{1230}{W/m^2}$, thấp hơn giá trị hiện đại 10 phần trăm [@dufresne2008].

Phương pháp này chính là phương pháp của bài thực hành bầu trời tối ở Chương 4. Theo @eq:tel-extinction, không khí làm một chùm sáng mờ đi một số cấp sao cố định cho mỗi khối khí quyển, nên các phép đo ở nhiều khối khí quyển nằm trên một đường thẳng, và đường thẳng đó, kéo ngược về khối khí quyển bằng không, cho thông lượng phía trên không khí. Phương pháp có hai điểm yếu. Không khí thay đổi trong ngày, chủ yếu qua hơi nước của nó, và khi đó đường không còn thẳng. Và ánh sáng tử ngoại dưới khoảng $\qty{300}{nm}$ cùng một số phần của vùng hồng ngoại không bao giờ đến được mặt đất, nên không phép đo nào trên mặt đất có thể thấy chúng. Trong một thế kỉ, các nhà thiên văn đo Mặt Trời từ những ngọn núi cao và những sa mạc khô, và các giá trị của họ tản mát trong vài phần trăm. Lời giải là đi lên phía trên không khí.

## Một bức xạ kế trong không gian

Các vệ tinh đã đo ánh sáng của Mặt Trời liên tục từ năm 1978. Những vệ tinh tốt nhất dùng một ý tưởng đơn giản: so sánh sự đốt nóng bằng ánh sáng Mặt Trời với sự đốt nóng bằng điện, vốn đo được theo oát chính xác đến một phần triệu.

::: experiment xp:str-tim (Thiết bị theo dõi tổng độ rọi)
Thiết bị theo dõi tổng độ rọi (Total Irradiance Monitor, TIM) bay trên vệ tinh SORCE từ năm 2003 đến năm 2020, và một bản sao của nó đã bay trên Trạm Vũ trụ Quốc tế từ năm 2018 dưới tên TSIS-1 [@kopp2005; @kopp2021]. Trong mỗi bức xạ kế trong bốn bức xạ kế của nó, ánh sáng Mặt Trời đi qua một lỗ chính xác, một lỗ tròn có diện tích khoảng $\qty{0.5}{cm^2}$ được đo trong phòng thí nghiệm [@butler2008]. Phía sau lỗ, ánh sáng rơi vào một cái hốc, một hình nón có mặt trong được bôi đen bằng một lớp đen kim loại của niken và phốtpho, @fig:str-tim. Thành hốc phản xạ ít hơn 1 phần trăm ánh sáng, và hình dạng của nón gửi phần lớn phần phản xạ đó trở lại các thành, nên cái hốc hấp thụ gần như toàn bộ ánh sáng. Một bộ đốt nóng trên nón giữ nhiệt độ của nó không đổi. Một cửa chắn ở phía trước mở ra rồi đóng lại, lặp đi lặp lại. Khi cửa mở, ánh sáng Mặt Trời làm nón ấm lên, và bộ đốt nóng cung cấp ít công suất điện hơn để giữ nhiệt độ như cũ. Độ giảm $\Delta P$ của công suất điện bằng công suất của ánh sáng Mặt Trời đã đi qua lỗ có diện tích $A$, nên thông lượng là $\Delta P/A$.
:::

::: figure fig:str-tim {fig=a1-07-tim width=0.8}
Một bức xạ kế thay thế bằng điện, trên một mặt cắt qua trục của nó. Ánh sáng Mặt Trời đi qua cửa chắn và một lỗ chính xác có diện tích $A$ đã biết, rồi rơi vào một nón đen. Một bộ đốt nóng giữ nón ở một nhiệt độ cố định. Khi cửa chắn mở, công suất của bộ đốt nóng giảm đi $\Delta P$, bằng công suất của ánh sáng Mặt Trời, và thông lượng là $\Delta P/A$. Vẽ theo Thiết bị theo dõi tổng độ rọi [@kopp2005]; không theo tỉ lệ.
:::

TIM cho $\qty{1360.8}{W/m^2} \pm \qty{0.5}{W/m^2}$ ở lần cực tiểu Mặt Trời năm 2008, thấp hơn giá trị khoảng $\qty{1365.4}{W/m^2}$ của các thiết bị trước nó [@kopp2011]. Chênh lệch là 0,34 phần trăm, gấp chín lần độ bất định của TIM. Các thử nghiệm trong một phòng thí nghiệm với một tia laser và một buồng chân không đã tìm ra nguyên nhân. Trong các bức xạ kế cũ, lỗ chính xác nằm sâu bên trong, phía sau một lỗ mở rộng hơn ở phía trước. Ánh sáng đi vào qua lỗ mở rộng hơn, tán xạ trên các thành rồi đi qua lỗ chính xác đã cộng thêm vào số đọc. TIM đặt lỗ chính xác ở phía trước, và số đọc của nó khớp với chuẩn tham chiếu trong phòng thí nghiệm [@kopp2011]. Từ đó các bức xạ kế khác đã dịch dần về phía giá trị của TIM.

## Ba mươi năm ánh sáng Mặt Trời

Không bức xạ kế nào hoạt động suốt toàn bộ thời gian từ năm 1978. Mỗi chiếc bay trong một số năm và có thang đo riêng, nên bản ghi tổng độ rọi Mặt Trời là một chuỗi tổng hợp: các thiết bị được nối với nhau ở chỗ chúng chồng lên nhau, và mức của cả chuỗi được đặt bằng giá trị trung bình của các thiết bị, có trọng số theo độ bất định của chúng [@dudokdewit2017; @kopp2025tsi]. @fig:str-tsi cho thấy chuỗi tổng hợp từ năm 1978 đến năm 2025.

Thông lượng tăng lên và giảm xuống theo chu kì mười một năm của vết đen Mặt Trời. Giá trị trung bình trong một năm là từ $\qty{1361.1}{W/m^2}$ đến $\qty{1361.4}{W/m^2}$ ở bốn lần cực tiểu năm 1986, 1996, 2008 và 2019, và từ $\qty{1362.0}{W/m^2}$ đến $\qty{1362.4}{W/m^2}$ ở bốn lần cực đại: một thay đổi khoảng $\qty{0.9}{W/m^2}$, tức 0,07 phần trăm. Mặt Trời sáng hơn khi nó có nhiều vết đen hơn, vì những mảng sáng quanh các nhóm vết đen bù lại nhiều hơn phần tối của các vết đen. Trong vài ngày, thông lượng thay đổi nhiều hơn. Khi một nhóm vết đen lớn đi ngang qua đĩa, thông lượng giảm tới vài phần mười phần trăm. Ngày thấp nhất của bản ghi, 29 tháng 10 năm 2003, cho $\qty{1358.3}{W/m^2}$, thấp hơn giá trị trung bình của năm quanh nó $\qty{3.5}{W/m^2}$, tức 0,26 phần trăm.

Các thanh sai số trong @fig:str-tsi là vài phần mười oát trên mét vuông trong những năm đầu và nhỏ hơn một phần mười sau năm 2003. Chúng chỉ cho độ tản mát từ ngày này sang ngày khác. Mức của chuỗi thì kém chắc chắn hơn: chuỗi tổng hợp năm 2008 nằm cao hơn giá trị của TIM khoảng $\qty{0.5}{W/m^2}$, và một chuỗi tổng hợp thứ hai, được lập từ các thiết bị khác ở Đài Thiên văn Hoàng gia Bỉ, nằm cao hơn chuỗi này $\qty{1.6}{W/m^2}$ từ năm 2003 đến năm 2025 [@dewitte2016]. Các thay đổi của Mặt Trời được biết rõ hơn nhiều so với mức của nó.

::: figure fig:str-tsi {fig=a1-07-tsi width=1}
Tổng độ rọi Mặt Trời từ năm 1978 đến năm 2025, chuỗi tổng hợp Community-Consensus của mọi bức xạ kế trong không gian [@kopp2025tsi]. Đường mảnh màu xám: giá trị trung bình của mỗi 27 ngày, một vòng quay của Mặt Trời. Đường đậm: giá trị trung bình trong một năm. Các điểm có thanh: một mẫu các giá trị trung bình 27 ngày, cứ bốn năm một điểm, với độ bất định từ ngày này sang ngày khác ($1\sigma$). Vòng tròn rỗng: ngày đơn lẻ thấp nhất, 29 tháng 10 năm 2003. Các chu kì vết đen được đánh số ở cực đại của số vết đen (nguồn: WDC-SILSO, Đài Thiên văn Hoàng gia Bỉ, Brussels) [@silso2026].
:::

## Hằng số mặt trời

Thông lượng của toàn bộ ánh sáng Mặt Trời, đo phía trên không khí và quy về khoảng cách 1 au, là tổng độ rọi Mặt Trời. Giá trị trung bình của nó qua một chu kì Mặt Trời là **hằng số mặt trời**,
$$ F_\oplus = \qty{1361}{W/m^2} , $$
giá trị mà Chương 4 đã dùng. IAU lấy $\qty{1361}{W/m^2}$ làm hằng số mặt trời danh định [@prsa2016]. Nhiều sách kí hiệu nó là $S$.

Cái tên này có trước các phép đo cho thấy các thay đổi. Mặt Trời thay đổi công suất phát ra khoảng 0,1 phần trăm qua một chu kì, và vài phần mười phần trăm trong một số ngày. Thông lượng đến Trái Đất thay đổi nhiều hơn thế nhiều, vì khoảng cách từ Trái Đất đến Mặt Trời thay đổi. Quỹ đạo có tâm sai 0,0167, nên khoảng cách chạy từ 0,9833 au vào đầu tháng 1 đến 1,0167 au vào đầu tháng 7, và theo @eq:tel-inverse-square thông lượng phía trên không khí chạy từ $\qty{1361}{W/m^2} / 0.9833^2 = \qty{1408}{W/m^2}$ đến $\qty{1361}{W/m^2} / 1.0167^2 = \qty{1317}{W/m^2}$. Đó là $\pm 3.4$ phần trăm trong năm, gấp ba mươi lần thay đổi qua một chu kì. Vì thế hằng số mặt trời được cho ở 1 au.

## Độ trưng của Mặt Trời

Mặt Trời phát ánh sáng ra mọi hướng. Vẽ một mặt cầu bán kính $\qty{1}{au}$ quanh nó, @fig:str-sphere. Mỗi giây toàn bộ công suất của Mặt Trời đi qua mặt cầu này, và ánh sáng gần như như nhau ở mọi điểm của nó. Vậy theo @eq:tel-luminosity, độ trưng của Mặt Trời bằng hằng số mặt trời nhân với diện tích của mặt cầu:
$$ L_\odot = 4\pi\, (\qty{1}{au})^2 \, F_\oplus . $$ {#eq:str-luminosity}

::: figure fig:str-sphere {fig=a1-07-sphere width=0.8}
Một mặt cầu bán kính 1 au quanh Mặt Trời. Mỗi mét vuông của nó nhận hằng số mặt trời $F_\oplus$, và toàn bộ diện tích $4\pi\,(\qty{1}{au})^2$ của nó mang độ trưng của Mặt Trời. Trái Đất nhận ánh sáng rơi trên đĩa của nó, có diện tích $\pi R_\oplus^2$. Không theo tỉ lệ.
:::

::: example ex:str-luminosity (Độ trưng của Mặt Trời từ hằng số mặt trời)
TIM cho $F_\oplus = \qty{1360.8}{W/m^2} \pm \qty{0.5}{W/m^2}$, và đơn vị thiên văn đúng bằng $\const{au}$. Tìm độ trưng của Mặt Trời cùng độ bất định của nó, và phần độ trưng mà Trái Đất nhận được. Lấy $R_\oplus = \qty{6371}{km}$ là bán kính trung bình của Trái Đất.

Diện tích của mặt cầu là $4\pi \times (\const{au})^2 = \qty{2.8123e23}{m^2}$. Theo @eq:str-luminosity,
$$ L_\odot = \qty{2.8123e23}{m^2} \times \qty{1360.8}{W/m^2} = \qty{3.8270e26}{W} . $$
Đơn vị thiên văn là chính xác, nên sai số tương đối của $L_\odot$ bằng sai số tương đối của $F_\oplus$, $0.5/1360.8 = 0.037$ phần trăm, và $L_\odot = \qty{3.8270e26}{W} \pm \qty{0.0014e26}{W}$.

Trái Đất nhận ánh sáng rơi trên đĩa của nó, $\pi R_\oplus^2 = \pi \times (\qty{6.371e6}{m})^2 = \qty{1.275e14}{m^2}$, nên nó nhận được $\qty{1.275e14}{m^2} \times \qty{1361}{W/m^2} = \qty{1.74e17}{W}$. Đó là $\qty{1.74e17}{W} / \qty{3.83e26}{W} = 4.5 \times 10^{-10}$ độ trưng, một nửa phần tỉ.
:::

IAU lấy $L_\odot = \qty{3.828e26}{W}$ làm độ trưng danh định của Mặt Trời [@prsa2016], nằm trong độ bất định của ví dụ. Một giá trị danh định là một con số cố định, không phải phép đo tốt nhất của thời điểm đó. Nó là một đơn vị: một ngôi sao có "2 độ trưng Mặt Trời" phát ra $\qty{7.656e26}{W}$, và con số đó không thay đổi khi một bức xạ kế mới cho một thông lượng hơi khác. IAU đã cố định năm giá trị như vậy vào năm 2015.

| Giá trị danh định | Kí hiệu | Giá trị |
| --- | --- | --- |
| bán kính của Mặt Trời | $R_\odot$ | $\qty{6.957e8}{m}$ |
| tổng độ rọi Mặt Trời | $F_\oplus$ | $\qty{1361}{W/m^2}$ |
| độ trưng của Mặt Trời | $L_\odot$ | $\qty{3.828e26}{W}$ |
| nhiệt độ hiệu dụng của Mặt Trời | $T_\mathrm{eff}$ | $\qty{5772}{K}$ |
| tham số khối lượng của Mặt Trời | $GM_\odot$ | $\qty{1.3271244e20}{m^3/s^2}$ |

Mục sau giải thích bán kính, nhiệt độ và tham số khối lượng.

## Công suất yếu so với khối lượng

Độ trưng rất lớn, nhưng Mặt Trời cũng lớn. Với mỗi kilôgam khối lượng của mình, nó phát ra
$$ \frac{L_\odot}{M_\odot} = \frac{\qty{3.828e26}{W}}{\qty{1.988e30}{kg}} = \qty{1.9e-4}{W/kg} . $$
Một người ngồi nghỉ tạo ra khoảng $\qty{100}{W}$ từ $\qty{70}{kg}$, tức $\qty{1.4}{W/kg}$, nhiều gấp bảy nghìn lần cho mỗi kilôgam. Một đống phân ủ tạo ra nhiều nhiệt hơn Mặt Trời so với khối lượng của nó. Mặt Trời chiếu sáng rực rỡ vì nó chứa một khối lượng khổng lồ, và nó không cần một nguồn mãnh liệt trong mỗi kilôgam. Nó cần một nguồn bền lâu. @sec:str-energy-source hỏi mỗi loại nguồn có thể kéo dài bao lâu.

::: check chk:str-solar-constant
1. Vì sao không phép đo nào trên mặt đất có thể cho hằng số mặt trời chính xác đến 0,1 phần trăm, dù dụng cụ tốt đến đâu?
2. Trong một bức xạ kế, công suất của bộ đốt nóng giảm $\qty{68.0}{mW}$ khi cửa chắn mở, và lỗ có diện tích $\qty{0.500}{cm^2}$. Tìm thông lượng.
3. Các bức xạ kế cũ đọc được $\qty{1365.4}{W/m^2}$. Chúng cho độ trưng của Mặt Trời bằng bao nhiêu?
4. Ngày 4 tháng 1, Trái Đất ở cách Mặt Trời 0,9833 au. Khi đó nó nhận nhiều hay ít ánh sáng Mặt Trời hơn ngày 4 tháng 7, và hơn kém một tỉ lệ bao nhiêu?
5. Sao Hỏa ở cách Mặt Trời 1,524 au. Một nhà thiên văn trên Sao Hỏa sẽ tìm được độ trưng của Mặt Trời bằng bao nhiêu, và vì sao?
:::
