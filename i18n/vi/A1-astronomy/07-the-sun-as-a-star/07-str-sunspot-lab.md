---
title: "Thí nghiệm: Mặt Trời quay"
source: content/A1-astronomy/07-the-sun-as-a-star/07-str-sunspot-lab.md
source_hash: 4bb17084
translator: agent:m1ch08
reviewed_by: ""
---

Làm sao ta biết Mặt Trời quay, khi ngày nào đĩa của nó trông cũng như nhau? Năm 1612, Galileo theo dõi các vết đen đi ngang qua đĩa và thấy Mặt Trời quay khoảng một vòng mỗi tháng [@fraknoi2022, Mục 15.2]. Bài thí nghiệm này lặp lại phép đo của ông trên năm ảnh SDO chụp vào tháng 5 năm 2024, @fig:str-lab-images. Bạn đánh dấu một nhóm vết đen trên mỗi ảnh, đọc kinh độ của nhóm trên Mặt Trời, rồi khớp một đường thẳng cho kinh độ theo thời gian. Độ dốc cho chu kì quay nhìn từ Trái Đất, và chuyển động của Trái Đất đổi nó thành chu kì thật.

::: figure fig:str-lab-images {fig=a1-07-lab-images width=1}
Năm ảnh của bài thí nghiệm, phía bắc ở trên và phía tây ở bên phải [@sdo2026]. Đó là Mặt Trời trong ánh sáng nhìn thấy qua thiết bị HMI của SDO lúc 0 h UT các ngày 4, 6, 8, 10 và 12 tháng 5 năm 2024 (ngày 4 tháng 5 lúc 0 h 30). Vòng tròn đánh dấu nhóm 13664 khi Mặt Trời mang nó đi ngang qua đĩa. Mỗi đĩa được vẽ bằng một sắc xám, với ba mức đậm hơn cho các vết. Ảnh do NASA/SDO và các nhóm khoa học AIA, EVE và HMI cung cấp.
:::

## Từ đĩa đến Mặt Trời

Trên ảnh, vết nằm trên một đĩa phẳng, nhưng thật ra nó nằm trên một mặt cầu. Hãy đo vị trí của vết so với tâm, lấy bán kính đĩa làm đơn vị: $X$ về phía tây, tức bên phải ảnh, và $Y$ về phía bắc. Tìm tâm và bán kính $R$ theo điểm ảnh từ các mép của đĩa. Nếu vết nằm ở điểm ảnh $(x, y)$, với $y$ đếm từ trên xuống như trong phần lớn các trình sửa ảnh, và tâm ở $(x_0, y_0)$, thì
$$ X = \frac{x - x_0}{R} , \qquad Y = \frac{y_0 - y}{R} . $$ {#eq:str-lab-xy}

Giả sử trục của Mặt Trời nằm trong mặt phẳng bầu trời, với cực bắc ở phía trên ảnh. SDO xoay ảnh sao cho phía bắc của Mặt Trời ở trên. Khi đó mỗi vĩ tuyến hiện ra thành một đường thẳng cắt ngang đĩa, @fig:str-lab-coords. Vết ở vĩ độ $\phi$ nằm ở độ cao $\sin\phi$ lần bán kính, nên
$$ \phi = \arcsin Y . $$ {#eq:str-lab-lat}
Vết quay trên một đường tròn bán kính $\cos\phi$. Kinh tuyến trung tâm chạy từ cực qua giữa đĩa. Ở kinh độ $\psi$ tính từ kinh tuyến này, vết cách trục một khoảng $X = \cos\phi\,\sin\psi$, và
$$ \psi = \arcsin \frac{X}{\cos\phi} . $$ {#eq:str-lab-lon}
Góc $\psi$ âm ở nửa phía đông của đĩa, bên trái, và dương ở nửa phía tây.

::: figure fig:str-lab-coords {fig=a1-07-lab-coords width=1}
Cách bài thí nghiệm đọc vị trí của một vết. (a) Đĩa như SDO cho thấy, phía bắc ở trên và phía tây ở bên phải, với trục Mặt Trời nằm trong mặt phẳng bầu trời. Các vĩ tuyến cách nhau $\qty{30}{°}$ hiện ra thành những đường thẳng, các kinh tuyến thành những nửa elip. Vết ở $X$, $Y$, lấy bán kính làm đơn vị, có vĩ độ $\phi = \arcsin Y$. (b) Mặt Trời nhìn từ phía trên cực bắc. Vết quay trên đường tròn bán kính $\cos\phi$, và nhìn từ Trái Đất, nó cách trục một khoảng $X = \cos\phi\,\sin\psi$. Vết được vẽ là nhóm 13664 ngày 8 tháng 5 năm 2024; $\psi$ được vẽ ở $\qty{40}{°}$ để thấy rõ góc.
:::

## Chu kì từ một đường thẳng

Mặt Trời quay đều, nên kinh độ của vết tăng đều theo thời gian $t$:
$$ \psi = \psi_0 + \omega t . $$ {#eq:str-lab-line}
Độ dốc $\omega$ là tốc độ quay, tính bằng độ mỗi ngày. Khớp đường thẳng qua các điểm bằng phương pháp bình phương tối thiểu, phương pháp của cuốn S22 Thống kê trong Math 3.0. Một vòng $\qty{360}{°}$ mất một chu kì giao hội, tức thời gian của một vòng quay nhìn từ Trái Đất:
$$ T_\mathrm{syn} = \frac{\qty{360}{°}}{\omega} . $$ {#eq:str-lab-tsyn}
Trái Đất chuyển động trên quỹ đạo cùng chiều với chiều quay của Mặt Trời. Vì vậy một vết phải quay hơn một vòng một chút mới lại hướng về phía Trái Đất, giống như với một hành tinh trong, @eq:kep-synodic-inner. Với $T_\mathrm{yr} = \qty{365.25}{d}$, chu kì thiên văn, tức chu kì quay so với các ngôi sao, suy ra từ
$$ \frac{1}{T_\mathrm{sid}} = \frac{1}{T_\mathrm{syn}} + \frac{1}{T_\mathrm{yr}} . $$ {#eq:str-lab-tsid}

## Thí nghiệm

::: lab lab:str-sun-rotation (Mặt Trời quay) {kind=home kit=phone}
*Mục tiêu.* Tìm chu kì quay của Mặt Trời từ một nhóm vết đen trên năm ảnh, cả nhìn từ Trái Đất lẫn so với các ngôi sao, kèm độ bất định.

*Dụng cụ.* Một chiếc điện thoại hay máy tính có trình sửa ảnh hiển thị vị trí con trỏ theo điểm ảnh. Năm ảnh HMI từ ngày 4 đến ngày 12 tháng 5 năm 2024 trong bộ dữ liệu `sdo-hmi`, hoặc chính những ảnh ấy trên trang web của SDO [@sdo2026]. Một máy tính bỏ túi hay bảng tính có thể khớp đường thẳng. Cho phương án trực tiếp: một cái hộp dài hay ống dài, một mẩu giấy nhôm, một cái ghim, băng dính và một tấm bìa trắng.

*Chuẩn bị.* Mở ảnh đầu tiên ở cỡ đầy đủ. Ghi lại thời điểm chụp, và kiểm tra rằng phía bắc ở trên. Trên những ảnh này, các vết của nhóm 13664 nằm phía nam xích đạo, bên dưới giữa đĩa.

*Các bước.*

1. Trên mỗi ảnh, đọc điểm ảnh của mép trái và mép phải của đĩa dọc theo một hàng đi qua giữa đĩa. Đọc mép trên và mép dưới dọc theo một cột. Tâm $(x_0, y_0)$ nằm chính giữa các mép, và $R$ bằng nửa bề rộng của đĩa.
2. Chọn nhóm 13664, nhóm được khoanh tròn trong @fig:str-lab-images, và trên mỗi ảnh đọc điểm ảnh $(x, y)$ ở giữa lõi tối lớn nhất của nhóm.
3. Tìm $X$ và $Y$ từ @eq:str-lab-xy, vĩ độ từ @eq:str-lab-lat và kinh độ từ @eq:str-lab-lon.
4. Tìm thời điểm $t$ của mỗi ảnh, tính bằng ngày kể từ 0 h UT ngày 4 tháng 5 năm 2024.

*Xử lí số liệu.*

1. Vẽ $\psi$ theo $t$ và khớp một đường thẳng, @eq:str-lab-line. Lấy độ dốc $\omega$ và độ bất định của độ dốc từ phép khớp.
2. Tìm chu kì giao hội từ @eq:str-lab-tsyn. Độ bất định tương đối của $T_\mathrm{syn}$ bằng độ bất định tương đối của $\omega$.
3. Tìm chu kì thiên văn từ @eq:str-lab-tsid. Một sai số $\delta T_\mathrm{syn}$ làm nó thay đổi một lượng $(T_\mathrm{sid}/T_\mathrm{syn})^2\,\delta T_\mathrm{syn}$.
4. So sánh các vĩ độ bạn tìm được ở năm lần đọc. Chúng phải khớp nhau trong khoảng một độ.

*Một bản ghi mẫu.* Vết của nhóm 13664 trên năm ảnh, theo @eq:str-lab-lat và @eq:str-lab-lon:

| ngày (tháng 5 năm 2024) | 4 | 6 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- |
| $t$ (ngày) | 0,02 | 2,00 | 4,00 | 6,00 | 8,00 |
| $X$ | $-0.617$ | $-0.243$ | 0,156 | 0,555 | 0,824 |
| $Y$ | $-0.306$ | $-0.298$ | $-0.306$ | $-0.314$ | $-0.312$ |
| $\phi$ (°) | $-17.8$ | $-17.4$ | $-17.8$ | $-18.3$ | $-18.2$ |
| $\psi$ (°) | $-40.4$ | $-14.8$ | 9,4 | 35,8 | 60,2 |

Phép khớp, @fig:str-lab-fit, cho $\psi_0 = \qty{-40.4}{°}$ và $\omega = \qty{12.61}{°/d} \pm \qty{0.09}{°/d}$, và mọi điểm đều cách đường thẳng không quá $\qty{0.6}{°}$. Theo @eq:str-lab-tsyn
$$ T_\mathrm{syn} = \frac{\qty{360}{°}}{\qty{12.61}{°/d}} = \qty{28.55}{d} , $$
với độ bất định tương đối $0.09/12.61 = 0.70$ phần trăm, tức $\qty{0.20}{d}$. Theo @eq:str-lab-tsid
$$ \frac{1}{T_\mathrm{sid}} = \frac{1}{\qty{28.55}{d}} + \frac{1}{\qty{365.25}{d}} , \qquad T_\mathrm{sid} = \qty{26.48}{d} , $$
với độ bất định $(26.48/28.55)^2 \times \qty{0.20}{d} = \qty{0.17}{d}$. Mặt Trời quay một vòng mất khoảng 25 ngày ở xích đạo và 28 ngày ở vĩ độ $\qty{40}{°}$ [@fraknoi2022, Mục 15.2]. Một vết ở gần $\qty{20}{°}$ phải có chu kì nằm giữa hai giá trị đó, và đúng là như vậy.

::: figure fig:str-lab-fit {fig=a1-07-lab-fit width=0.8}
Bản ghi mẫu: kinh độ $\psi$ của nhóm 13664 tính từ kinh tuyến trung tâm, theo thời gian $t$ kể từ 0 h UT ngày 4 tháng 5 năm 2024, theo @eq:str-lab-lat và @eq:str-lab-lon, cùng đường khớp @eq:str-lab-line. Độ dốc của đường là $\omega = \qty{12.61}{°/d} \pm \qty{0.09}{°/d}$, và các điểm cách đường thẳng không quá $\qty{0.6}{°}$.
:::

*Bản ghi của bạn.* Lập bảng tương tự với các số đọc của chính bạn, và cho $\omega$, $T_\mathrm{syn}$ và $T_\mathrm{sid}$ kèm độ bất định. Sau đó làm lại với nhóm thứ hai, 13667, nằm phía bắc xích đạo trên các ảnh từ ngày 6 đến ngày 12 tháng 5.

*Phương án trực tiếp.* Lỗ kim cho thấy chính Mặt Trời, @fig:str-lab-pinhole. Bịt một đầu của hộp dài hay ống dài bằng giấy nhôm, rồi dùng ghim chọc một lỗ cỡ 1 mm trên đó. Dán một tấm bìa trắng vào bên trong đầu kia, và khoét một cửa sổ ở thành hộp gần tấm bìa. Đứng quay lưng về phía Mặt Trời và đặt hộp lên vai. Xoay hộp đến khi ảnh Mặt Trời rơi lên tấm bìa. Mặt Trời trải ra một góc $\qty{0.533}{°}$, nên hộp dài 1 m cho ảnh rộng $1000 \times 2\tan\qty{0.2665}{°} = \qty{9.3}{mm}$, còn hộp dài 2 m cho ảnh rộng $\qty{18.6}{mm}$. Lỗ kim làm nhòe ảnh đúng bằng bề rộng của lỗ, nên chỉ những nhóm lớn nhất hiện ra thành các đốm tối, vào gần cực đại của chu kì. Ảnh này quá nhỏ và quá nhòe để đo, vì thế phép đo dùng các ảnh của SDO.

::: figure fig:str-lab-pinhole {fig=a1-07-lab-pinhole width=0.8}
Phương án trực tiếp. Một lỗ kim trên giấy nhôm ở một đầu hộp dài 1 m cho ảnh Mặt Trời rộng $\qty{9.3}{mm}$ trên tấm bìa ở đầu kia. Đứng quay lưng về phía Mặt Trời và chỉ nhìn vào tấm bìa, qua một cửa sổ ở thành hộp. Hình nhỏ phóng to ảnh. Không theo tỉ lệ.
:::

*Những gì phương pháp không làm được.* Các công thức coi trục Mặt Trời nằm trong mặt phẳng bầu trời, nhưng vào tháng 5 trục nghiêng ra xa ta khoảng $\qty{3.4}{°}$. Khi đó giữa đĩa nằm ở vĩ độ $B_0 = \qty{-3.4}{°}$ trên Mặt Trời. Một vết gần giữa đĩa có vẻ lệch lên phía bắc $\qty{3.4}{°}$. Vì thế các vĩ độ mẫu nằm gần $\qty{-18}{°}$, trong khi vĩ độ thật của nhóm 13664 gần $\qty{-21}{°}$. Các kinh độ trong bộ dữ liệu, tính có kể đến $B_0$, cho $T_\mathrm{sid} = \qty{26.2}{d} \pm \qty{0.2}{d}$, nên các công thức đơn giản khiến Mặt Trời có vẻ quay chậm đi $\qty{0.3}{d}$. Gần rìa đĩa, $X$ thay đổi ít khi vết di chuyển, nên một sai số nhỏ của $X$ gây ra sai số lớn của $\psi$. Một nhóm vết cũng lớn lên và đổi hình dạng trong một tuần, nên điểm giữa của nó trôi đi một chút trên Mặt Trời. Năm ảnh trong tám ngày phủ chưa đến một phần ba vòng quay. Các vết ở vĩ độ khác quay với tốc độ khác, và một nhóm chỉ cho chu kì ở một vĩ độ.

::: safety
Không bao giờ nhìn vào Mặt Trời, bằng mắt thường hay qua ống nhòm, kính thiên văn hoặc điện thoại, kể cả lúc mặt trời mọc hay lặn. Tổn thương ở mắt không gây đau, và không lành lại được. Không bao giờ hướng ống nhòm, kính thiên văn hay camera điện thoại vào Mặt Trời. Với phương án trực tiếp, hãy đứng quay lưng về phía Mặt Trời và chỉ nhìn ảnh trên tấm bìa, không bao giờ nhìn qua lỗ kim. Kính lọc mua ở cửa hàng chỉ an toàn nếu được làm theo tiêu chuẩn ISO 12312-2 và không bị hỏng; bài thí nghiệm này không cần kính lọc. Bản thân phép đo chỉ dùng các ảnh của SDO.
:::
:::

Galileo vẽ các vết bằng tay, ngày này qua ngày khác. Giờ đây năm tấm ảnh và một đường thẳng cho chu kì với sai số dưới một phần trăm. Sai số lớn nhất còn lại là độ nghiêng của trục.
