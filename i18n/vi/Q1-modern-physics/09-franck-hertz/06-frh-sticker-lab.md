---
title: "Thực hành: màu nào làm miếng dán phát sáng?"
source: content/Q1-modern-physics/09-franck-hertz/06-frh-sticker-lab.md
source_hash: "b3d1884e"
translator: agent
reviewed_by: ""
---

Miếng dán dạ quang còn sáng xanh lục nhiều phút sau khi tắt đèn. Chiếu nó bằng ánh sáng đỏ thì chẳng có gì xảy ra, dù ánh sáng mạnh đến đâu hay chiếu lâu đến đâu. Ở đây ánh sáng cũng có một ngưỡng, như các electron trong ống Franck-Hertz. Bạn có thể kiểm tra điều này bằng các LED ở Chương 4.

## Ánh sáng biết chờ

Phần lớn miếng dán dạ quang ngày nay chứa stronti aluminat, $\mathrm{SrAl_2O_4}$, với một chút europi và dysprosi trong tinh thể [@matsuzawa1996]. Ion europi hấp thụ ánh sáng tím hay lam và phát ra ánh sáng xanh lục gần $\qty{520}{nm}$, tức là nó phát huỳnh quang. Ánh sáng mà một chất còn phát ra rất lâu sau khi ánh sáng kích thích nó đã tắt được gọi là **lân quang**. Ở vật liệu này, ánh sáng còn lại kéo dài hàng giờ, và những mẫu tốt nhất vẫn còn thấy được sau hơn 30 giờ [@vandeneeckhout2010].

Hai quá trình khác nhau ở chỗ năng lượng chờ ở đâu, @fig:frh-fluor-phos. Trong huỳnh quang, electron bị kích thích rơi về ngay. Trong lân quang, trước hết nó rơi vào một cái bẫy, một trạng thái của tinh thể nằm thấp hơn mức kích thích một chút. Từ bẫy, nó không thể phát sáng mà rơi về, nên phải chờ tới khi chuyển động nhiệt của tinh thể ngẫu nhiên nâng nó ra. Sau đó nó rơi về như trong huỳnh quang. Độ sâu $E_\mathrm{t}$ của các bẫy trong những miếng dán này được cho là khoảng $\qty{0.65}{eV}$. Với độ sâu ấy, nhiệt độ phòng làm bẫy cạn dần trong nhiều giờ [@vandeneeckhout2010]. Bẫy nông hơn nhiều sẽ cạn quá nhanh, còn bẫy sâu hơn nhiều thì ở nhiệt độ phòng hầu như không cạn.

::: figure fig:frh-fluor-phos {fig=q1-09-fluor-phos width=1}
Hai cách mà ánh sáng bị hấp thụ thoát ra trở lại, vẽ thành giản đồ mức đơn giản. (a) Huỳnh quang: electron mất một phần năng lượng thành nhiệt rồi rơi về ngay, phát một photon xanh lục. (b) Lân quang: electron rơi vào một cái bẫy. Chuyển động nhiệt của tinh thể nâng nó ra sau đó, và chỉ khi ấy photon xanh lục mới thoát ra. Độ sâu bẫy $\qty{0.65}{eV}$ là giá trị được đề xuất cho stronti aluminat [@vandeneeckhout2010].
:::

Ánh sáng nào nạp được miếng dán? @fig:frh-sticker-spectra cho hai phổ của vật liệu do Matsuzawa và cộng sự đo. Phổ kích thích cho độ mạnh của ánh sáng xanh lục ứng với từng bước sóng của ánh sáng kích thích. Trong tinh thể, các trạng thái kích thích của europi tạo thành một dải rộng chứ không phải các mức sắc nét. Vì thế photon nào đủ năng lượng để lên tới dải cũng có thể bị hấp thụ, giống như electron nào vượt ngưỡng cũng có thể kích thích nguyên tử. Đường cong kích thích cao trong vùng tử ngoại và giảm mạnh khi bước sóng vượt quá $\qty{430}{nm}$. Ở $\qty{450}{nm}$, nơi đường cong đã công bố kết thúc, nó chỉ còn 40 phần trăm giá trị đỉnh. Phổ phát xạ chính là ánh sáng xanh lục ấy, với đỉnh ở $\qty{525}{nm}$ theo cách đọc hình này.

::: figure fig:frh-sticker-spectra {fig=q1-09-sticker-spectra width=1}
Phổ kích thích và phổ phát xạ của $\mathrm{SrAl_2O_4}$ pha europi và dysprosi, đọc từ Hình 3 của Matsuzawa và cộng sự [@matsuzawa1996]. Cả hai đều là giá trị tương đối, với đỉnh đặt bằng 100. Đường cong kích thích được đo tới $\qty{450}{nm}$. Các vạch thẳng đứng đánh dấu đỉnh của bốn LED, và thang phía trên cho năng lượng photon $E_\mathrm{ph} = hc/\lambda$.
:::

Thang dọc cạnh trên của hình đổi mỗi bước sóng thành một năng lượng photon. Photon đỏ $\qty{630}{nm}$ mang $\qty{1.97}{eV}$, ít hơn $\qty{2.38}{eV}$ của photon xanh lục $\qty{520}{nm}$ sẽ thoát ra. Ở đây một photon đi vào cho nhiều nhất một photon đi ra, và photon ra không thể mang nhiều năng lượng hơn photon vào. Vì thế ánh sáng đỏ không thể tạo ra ánh sáng xanh lục. Ánh sáng đỏ mạnh hơn chỉ mang tới nhiều photon hơn, mỗi photon vẫn có năng lượng nhỏ như cũ. Photon xanh lục $\qty{525}{nm}$, với $\qty{2.36}{eV}$, cũng không đủ, dù nó gần khớp với ánh sáng phát ra. Trước hết ion europi phải được nâng lên cao hơn, và nó mất một phần năng lượng thành nhiệt rồi mới phát ánh sáng xanh lục. Vậy ngưỡng nằm trên năng lượng của ánh sáng phát ra, gần cuối đường cong kích thích. Photon lam $\qty{450}{nm}$ mang $\qty{2.76}{eV}$, còn photon tím $\qty{405}{nm}$ mang $\qty{3.06}{eV}$.

## Bài thực hành

::: lab lab:frh-sticker-threshold (Màu nào làm miếng dán phát sáng?) {kind=home kit=maker}
*Mục tiêu.* Nạp một miếng dán dạ quang bằng ánh sáng đỏ, xanh lục, lam và tím trong cùng một khoảng thời gian. Đo ánh sáng của nó bằng camera điện thoại và tìm xem ngưỡng nằm giữa hai năng lượng photon nào.

*Dụng cụ.* Một miếng dán dạ quang bằng stronti aluminat, rộng khoảng $\qty{2}{cm}$. Các LED đỏ, xanh lục, lam và tím của bộ dụng cụ, bảng mạch, một điện trở $\qty{470}{\ohm}$, một điện trở $\qty{220}{\ohm}$ và dây nối. Một hộp đựng giày có khoét lỗ trên nắp cho camera điện thoại, và băng dính đen. Một điện thoại có ứng dụng camera cho phép cố định thời gian phơi sáng và ISO.

*Lắp đặt.* Dán miếng dán xuống đáy hộp. Cố định một LED cao $\qty{3}{cm}$ phía trên nó trên một giá nhỏ bằng bìa, sao cho LED chiếu sáng cả miếng dán, @fig:frh-sticker-lab (a). Đặt điện thoại lên nắp, camera ngay trên lỗ. Dán kín các mép bằng băng dính để ánh sáng trong phòng không lọt vào.

::: figure fig:frh-sticker-lab {fig=q1-09-sticker-lab width=1}
(a) Hộp tối: LED cao $\qty{3}{cm}$ phía trên miếng dán, và điện thoại đặt trên lỗ ở nắp. (b) Một bản ghi mô phỏng: giá trị kênh xanh lục của miếng dán $\qty{5}{s}$ sau khi nạp $\qty{10}{s}$, theo năng lượng photon của LED. Mỗi LED có ba lần đo. Đường nét đứt là mức tối. Các số đọc lấy từ một mô hình của đường cong kích thích ở @fig:frh-sticker-spectra, không phải từ bộ dụng cụ thật.
:::

*Các bước.*

1. Để miếng dán trong hộp đóng kín ít nhất một giờ, cho ánh sáng cũ của nó tắt hẳn.
2. Đặt camera ở chế độ phơi sáng cố định, chẳng hạn $\qty{1}{s}$ ở ISO 1600, và tắt đèn flash.
3. Chụp một ảnh khi LED tắt. Ảnh này cho mức tối.
4. Bật LED đỏ qua điện trở $\qty{470}{\ohm}$ trong $\qty{10}{s}$. Tắt nó, chờ $\qty{5}{s}$ rồi chụp ảnh.
5. Chờ 30 phút cho ánh sáng tắt rồi lặp lại. Đo ba lần với mỗi LED.
6. Làm tương tự với các LED xanh lục, lam và tím. Sau đó lặp lại các lần đo với LED đỏ, dùng điện trở $\qty{220}{\ohm}$, cho dòng điện lớn gấp khoảng hai lần.

*Phân tích.* Mở từng ảnh trong một phần mềm sửa ảnh và đọc giá trị trung bình của kênh xanh lục, từ 0 đến 255, trên vùng miếng dán. Tìm giá trị trung bình và độ lệch chuẩn của ba lần đo với mỗi LED. Trừ đi giá trị trung bình của các ảnh tối. Vẽ độ sáng theo năng lượng photon $E_\mathrm{ph} = hc/\lambda$ tại đỉnh của mỗi LED.

*Một bản ghi mẫu.* Các số đọc trong @tbl:frh-sticker-record là mô phỏng, không phải đo thật. Mô hình cho mỗi LED cùng một số photon mỗi giây. Nó coi độ sáng tỉ lệ với đường cong kích thích ở @fig:frh-sticker-spectra, và bằng không khi bước sóng vượt quá điểm cuối $\qty{450}{nm}$ của đường cong. Nó cộng thêm mức tối bằng 4 và một sai số ngẫu nhiên 2,5 vào mỗi số đọc. Hãy tự chụp ảnh và dùng số liệu của chính bạn.

| LED | $\lambda$ (nm) | $E_\mathrm{ph}$ (eV) | số đọc | trung bình | độ lệch chuẩn |
| --- | --- | --- | --- | --- | --- |
| không bật (tối) | | | 2; 5; 7 | 4,7 | 2,5 |
| đỏ | 630 | 1,97 | 8; 7; 4 | 6,3 | 2,1 |
| đỏ, dòng điện gấp đôi | 630 | 1,97 | 5; 3; 1 | 3,0 | 2,0 |
| xanh lục | 525 | 2,36 | 3; 6; 5 | 4,7 | 1,5 |
| lam | 450 | 2,76 | 64; 62; 64 | 63,3 | 1,2 |
| tím | 405 | 3,06 | 123; 124; 126 | 124,3 | 1,5 |

: Một bản ghi mô phỏng: giá trị kênh xanh lục của miếng dán, từ 0 đến 255, trong các ảnh chụp $\qty{5}{s}$ sau khi nạp $\qty{10}{s}$. Các số đọc lấy từ một mô hình, không phải từ bộ dụng cụ thật. {#tbl:frh-sticker-record}

*Kết quả.* Sau khi trừ mức tối, LED đỏ cho $1{,}7 \pm 1{,}9$ và LED xanh lục cho $0{,}0 \pm 1{,}7$. Mỗi sai số là sai số chuẩn của hiệu hai giá trị trung bình của ba lần đo. Cả hai đều không phải là ánh sáng phát ra. LED đỏ với dòng điện gấp đôi cũng không cho ánh sáng nào. LED lam cho 58,7 và LED tím cho 119,7, cả hai đều cao hơn hẳn mức tối, @fig:frh-sticker-lab (b). Vậy ngưỡng nằm giữa $\qty{2.36}{eV}$ và $\qty{2.76}{eV}$, giữa LED xanh lục và LED lam. LED tím nạp miếng dán mạnh gấp 2,0 lần LED lam, đúng như đường cong kích thích cho với cùng số photon, 80,2 so với 40,2.

*Những điều cần lưu ý.* Các LED thật cho số photon khác nhau, còn bản ghi giả thiết chúng bằng nhau. Điều này làm thay đổi tỉ số giữa tím và lam, nhưng không làm thay đổi ngưỡng, vì LED đỏ với dòng điện gấp đôi vẫn không cho gì. Ánh sáng của một LED trải rộng trên 20 đến $\qty{30}{nm}$, nên LED xanh lục cũng phát vài photon ở bước sóng ngắn hơn. Nhiều LED lam có đỉnh gần $\qty{470}{nm}$, ngoài vùng đã đo của đường cong kích thích, và một LED lam như vậy có thể chỉ nạp miếng dán yếu. Miếng dán bằng kẽm sunfua, loại vật liệu cũ hơn, có đường cong khác. Camera cũng thêm nhiễu của riêng nó. Ảnh phơi sáng $\qty{1}{s}$ trong bóng tối có thể có vài điểm ảnh nóng, nên hãy đọc giá trị trung bình trên cả miếng dán.

*Bản ghi của bạn.* Lập bảng tương tự với ảnh của chính bạn. Thêm các LED cam và vàng, và xem ngưỡng của bạn có nằm giữa cùng hai màu ấy không. Sau đó, sau một lần nạp bằng LED tím, cứ mỗi phút chụp một ảnh và vẽ độ sáng theo thời gian.
:::

::: safety
Luôn mắc nối tiếp với LED một điện trở ít nhất $\qty{220}{\ohm}$. Đừng nhìn vào LED tím ở khoảng cách gần. Mắt thấy ánh sáng $\qty{405}{nm}$ của nó mờ, nên bạn không nhận ra rằng nó rất mạnh. Đừng dùng đèn UV hay LED UV, dù chúng nạp miếng dán tốt nhất.
:::

::: check chk:frh-sticker
1. Một miếng dán bằng vật liệu khác phát sáng màu cam, gần $\qty{600}{nm}$. Xét riêng về năng lượng, ánh sáng xanh lục $\qty{525}{nm}$ có nạp được nó không?
2. Vì sao một bẫy sâu $\qty{0.65}{eV}$ cho ánh sáng kéo dài ở nhiệt độ phòng, nơi $k_\mathrm{B}T = \qty{0.025}{eV}$, còn một bẫy sâu $\qty{0.2}{eV}$ thì không?
3. Trong bản ghi mẫu, LED lam cho bao nhiêu phần ánh sáng so với LED tím? Đường cong nào trong hai đường cong ở @fig:frh-sticker-spectra cho tỉ số ấy?
:::
