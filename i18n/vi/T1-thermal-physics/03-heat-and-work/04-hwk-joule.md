---
title: Thí nghiệm của Joule
source: content/T1-thermal-physics/03-heat-and-work/04-hwk-joule.md
source_hash: "3dc6a02b"
translator: agent
reviewed_by: ""
---

Năm 1849, Joule đo được nước ấm lên chừng một phần ba kelvin. Nhiệt kế của ông là những ống thủy tinh chứa thủy ngân, đọc bằng mắt. Thế mà kết quả của ông lệch giá trị ngày nay không quá \qty{0.7}{\%}, như @sec:hwk-first-law đã kể. Làm sao ông đạt được độ chính xác ấy? Mục này theo dõi một loạt thí nghiệm của ông, 40 lần đo với nước, bằng chính các con số của ông [@joule1850]. Ta xem bộ dụng cụ, những hao hụt ông đã hiệu chỉnh và độ phân tán của các lần đo.

## Bánh guồng

Trung tâm của bộ dụng cụ là bánh guồng trên @fig:hwk-paddle, vẽ theo bản hình của Joule. Bánh làm bằng đồng thau, quay trên trục thẳng đứng bên trong bình đồng đỏ. Tám bộ cánh quay cùng trục, và xen giữa chúng là bốn bộ cánh cố định. Các cánh cố định giữ cho nước không bị cuốn theo các cánh quay. Nhờ vậy mỗi vòng quay khuấy nước thật mạnh, và công đi vào các xoáy nước, rồi các xoáy này sớm tắt dần thành nội năng.

::: figure fig:hwk-paddle {fig=t1-03-paddle width=1}
Bánh guồng của Joule, vẽ đơn giản theo các Hình 1 và 2 trong bài báo năm 1850 của ông [@joule1850]. (a) Mặt cắt qua bình đồng. Các cánh trên trục quay giữa những cánh cố định chìa vào từ thành bình. (b) Nhìn từ trên xuống, với tám cánh quay và bốn cánh cố định ở thành bình.
:::

Hai quả nặng bằng chì, mỗi quả khoảng \qty{13.2}{kg}, treo vào dây. Mỗi dây vắt qua một ròng rọc gỗ đường kính \qty{0.30}{m}, rồi quấn quanh một tang trống trên trục, phía trên bình. Các quả nặng rơi khoảng \qty{1.60}{m} xuống sàn và quay bánh guồng trong khi rơi. Sau đó Joule tháo tang trống khỏi trục, kéo các quả nặng lên lại rồi gắn tang trống vào như cũ. Hai mươi lần rơi làm thành một lần đo, kéo dài 35 phút, và ông đọc nhiệt kế đặt trong bình trước và sau mỗi lần đo. Nhờ luyện tập, ông đọc được một thay đổi chừng 1/200 độ Fahrenheit, tức \qty{0.003}{K}.

## Những hao hụt mà Joule đã hiệu chỉnh

Mục đích thì rõ ràng: lấy công của các quả nặng rơi chia cho độ ấm lên của nước. Nhưng phần năng lượng nào đi lạc cũng sẽ làm lệch kết quả. Joule lần ra từng hao hụt như thế và đo độ lớn của nó.

- *Nhiệt lượng từ căn phòng.* Bình không cách nhiệt hoàn toàn. Nếu phòng ấm hơn nước, nước nhận nhiệt lượng từ phòng, ngoài công từ bánh guồng. Vì thế sau mỗi lần đo, Joule để bình thêm 35 phút với bánh guồng đứng yên. Thay đổi trong *lần đo bức xạ* này cho biết căn phòng đã đưa vào bao nhiêu, và ông trừ phần đó khỏi độ ấm lên.
- *Ma sát của ròng rọc.* Một phần công của các quả nặng đi vào trục ròng rọc chứ không vào nước. Joule đo ma sát này trong một thí nghiệm riêng. Nó tương đương một quả nặng \qty{184}{g}, nên ông coi các quả nặng nhẹ đi đúng chừng ấy.
- *Tốc độ lúc chạm sàn.* Các quả nặng chạm sàn với tốc độ \qty{6.1}{cm/s}, và động năng của chúng mất ở đó. Năng lượng này bằng công của một lần rơi \qty{0.19}{mm}, nên ông trừ chừng ấy khỏi độ cao của mỗi lần rơi.
- *Độ đàn hồi của dây.* Dây giãn ra dưới sức nặng của quả nặng. Khi quả nặng dừng trên sàn, dây co lại và quay bánh guồng thêm một chút. Joule cộng thêm công này, \qty{1.15}{J} cho mỗi lần rơi.
- *Bình và bánh guồng.* Chúng nóng lên cùng với nước, nên cũng lấy một phần năng lượng. Từ khối lượng của chúng và nhiệt lượng mà đồng đỏ và đồng thau cần để nóng lên, Joule thấy chúng tương đương \qty{0.275}{kg} nước thêm vào.

Joule còn cộng 0,0009 độ Fahrenheit vào mỗi độ ấm lên. Phần lớn là vì trong các lần đo bức xạ, căn phòng ấm hơn bình một chút so với lúc bánh guồng quay.

::: example ex:hwk-joule-trial (Một lần đo của Joule)
Trong lần đo 27 ở Bảng I của Joule, các quả nặng rơi tổng cộng 1263,99 insơ, tức \qty{32.105}{m}. Nước ấm lên 0,569 độ Fahrenheit, và ấm lên 0,004 độ trong lần đo bức xạ. Hai quả nặng cộng lại nặng \qty{26.318}{kg}, còn nước là \qty{6.041}{kg}. Tìm công trên mỗi kilôgam nước trên mỗi kelvin, và độ lớn của từng hiệu chỉnh.

*Giải.* Trừ \qty{0.184}{kg} cho ròng rọc, các quả nặng kéo bằng trọng lượng của \qty{26.134}{kg}. Quãng rơi của chúng, trừ $20 \times \qty{0.19}{mm} = \qty{3.8}{mm}$ cho tốc độ lúc chạm sàn, là \qty{32.101}{m}. Cộng $20 \times \qty{1.15}{J} = \qty{23}{J}$ cho dây, công là
$$ W = \qty{26.134}{kg} \times \qty{9.81}{m/s^2} \times \qty{32.101}{m} + \qty{23}{J} = \qty{8253}{J} . $$
Độ ấm lên là $0{,}569 - 0{,}004 + 0{,}0009 = 0{,}5659$ độ Fahrenheit. Một kelvin bằng 1,8 độ Fahrenheit, nên $\Delta T = \qty{0.3144}{K}$. Tính cả bình và bánh guồng, khối lượng là $m = \qty{6.041}{kg} + \qty{0.275}{kg} = \qty{6.316}{kg}$. Vậy
$$ \frac{W}{m\,\Delta T} = \frac{\qty{8253}{J}}{\qty{6.316}{kg} \times \qty{0.3144}{K}} = \qty{4156}{J/(kg.K)} . $$

*Kiểm tra.* Lần lượt bỏ từng hiệu chỉnh. Bỏ bình và bánh guồng, kết quả cao quá \qty{4.5}{\%}. Bỏ lần đo bức xạ, kết quả thấp quá \qty{0.7}{\%}, còn bỏ ma sát ròng rọc thì cao quá \qty{0.7}{\%}. Dây làm kết quả đổi \qty{0.3}{\%}, và tốc độ lúc chạm sàn chỉ \qty{0.01}{\%}. Tính trên cả 40 lần đo, căn phòng góp phần lớn hơn so với ở đây, khoảng \qty{2.3}{\%} độ ấm lên.
:::

## Bốn mươi lần đo

Sao không dừng ở một lần đo? Nhiệt kế đọc tới khoảng \qty{0.003}{K}, còn độ ấm lên khoảng \qty{0.31}{K}, nên một lần đọc có độ bất định chừng \qty{1}{\%}. Căn phòng cũng thay đổi theo những cách mà lần đo bức xạ chỉ bắt được đại khái. Vì thế Joule lặp lại toàn bộ quy trình 40 lần. @fig:hwk-trials cho kết quả của từng lần đo, tính như trong @ex:hwk-joule-trial.

::: figure fig:hwk-trials {fig=t1-03-trials width=0.8}
Công trên mỗi kilôgam nước trên mỗi kelvin từ mỗi lần đo trong 40 lần đo với nước của Joule, tính như trong @ex:hwk-joule-trial. Đây là số liệu thật, lấy từ Bảng I của ông [@joule1850]. Đường liền là giá trị trung bình, \qty{4165}{J/(kg.K)}, và dải tô màu rộng một độ lệch chuẩn, \qty{77}{J/(kg.K)}, về mỗi phía. Đường đứt nét là giá trị ngày nay, \qty{4186}{J/(kg.K)}.
:::

Các lần đo rải từ \qty{4025}{J/(kg.K)} đến \qty{4364}{J/(kg.K)}. Độ lệch chuẩn của chúng là \qty{77}{J/(kg.K)}, tức \qty{1.8}{\%}, và 29 trong 40 lần đo nằm trong khoảng đó. Trung bình của 40 lần đo tốt hơn bất kì lần đo riêng lẻ nào. Độ bất định của nó bằng độ lệch chuẩn chia cho $\sqrt{40}$, được \qty{12}{J/(kg.K)}, tức \qty{0.3}{\%}.

Joule tính từ các tổng của bảng chứ không từ từng lần đo, rồi làm thêm một bước nhỏ cuối cùng. Ông đã cân nước và chì trong không khí, nên quy kết quả về phép cân trong chân không. Bước này hạ kết quả đi \qty{0.12}{\%}. Giá trị cuối cùng của ông là 772,692 foot-pound công cho mỗi pound nước ấm lên một độ Fahrenheit. Theo đơn vị SI, đó là \qty{4157}{J/(kg.K)}, thấp hơn giá trị ngày nay \qty{0.7}{\%}.

Khoảng chênh ấy lớn hơn hai lần độ bất định của trung bình. Sự ngẫu nhiên trong các số đọc khó giải thích được nó, nên có lẽ còn sót một sai số nhỏ giống nhau ở mọi lần đo. Lặp lại phép đo làm độ phân tán nhỏ đi, nhưng không xóa được sai số mà mọi lần đo cùng mắc.

## Đương lượng cơ của nhiệt

Thời Joule, nhiệt lượng có đơn vị riêng. Ở Anh, một đơn vị nhiệt lượng làm một pound nước ấm lên một độ Fahrenheit. Ở Pháp, calo làm một gam nước ấm lên một độ Celsius. Khi đó tỉ số giữa công và nhiệt lượng là một con số phải đo.

::: definition def:hwk-mechanical-equivalent (Đương lượng cơ của nhiệt)
**Đương lượng cơ của nhiệt** là lượng công làm một vật ấm lên đúng bằng một đơn vị nhiệt lượng. Công này được thực hiện mà không có nhiệt lượng nào đi qua biên.
:::

Theo đơn vị của Joule, nó là 772 foot-pound cho mỗi đơn vị nhiệt lượng. Tính theo calo, nó là \qty{4.157}{J}, so với \qty{4.186}{J} ngày nay. @fig:hwk-history theo dõi các giá trị của ông từ năm 1843 đến năm 1878.

::: figure fig:hwk-history {fig=t1-03-history width=0.8}
Các giá trị đương lượng cơ của nhiệt mà Joule tìm được, tính bằng jun trên kilôgam nước trên kelvin. Năm 1843, ông dùng một cuộn dây quay giữa các nam châm và nước bị ép qua ống hẹp [@joule1843]. Năm 1845, ông dùng bánh guồng đầu tiên và sự lạnh đi của không khí khi giãn nở [@joule1845]. Các giá trị từ bánh guồng (chấm đặc) tiếp theo vào các năm 1847, 1850 và 1878 [@joule1847; @joule1850; @joule1878]. Đường đứt nét là giá trị ngày nay.
:::

Các giá trị ban đầu rải rộng, từ \qty{4143}{J/(kg.K)} đến \qty{4788}{J/(kg.K)}. Khi Joule cải tiến bánh guồng và nhiệt kế, chúng dần sát lại. Năm 1878, với một bộ dụng cụ mới, ông được 772,55 foot-pound, lệch giá trị năm 1850 chỉ \qty{0.02}{\%}. Hai giá trị khớp với nhau tốt hơn nhiều so với mức mỗi giá trị khớp với giá trị ngày nay. Một lần nữa, lặp lại được không có nghĩa là chính xác.

Ngày nay nhiệt lượng được đo bằng jun như mọi dạng năng lượng khác, nên không còn hệ số đổi nào phải đo. Con số Joule tìm ra đã trở thành tính chất của nước: năng lượng làm một kilôgam nước ấm lên một kelvin. Chương 4 gọi nó là nhiệt dung riêng. Calo vẫn còn dùng trong hóa học, và dưới dạng kilôcalo trên nhãn thực phẩm. Giờ đây calo được định nghĩa bằng \qty{4.184}{J}.

## Nước ấm hơn ở chân thác

Joule thấy cùng quá trình ấy cả bên ngoài phòng thí nghiệm. Dòng sông đổ qua vách đá thì mất thế năng. Dưới chân thác, bọt nước và các xoáy biến thế năng đó thành nội năng, như bánh guồng đã làm.

::: example ex:hwk-niagara (Nước thác Niagara)
Năm 1845, Joule viết rằng sau cú đổ cao 160 foot, nước sông Niagara sẽ ấm lên chừng một phần năm độ Fahrenheit [@joule1845]. Hãy kiểm tra ước lượng của ông bằng giá trị ngày nay. Thác cao \qty{48.8}{m}.

*Giải.* Mỗi kilôgam nước rơi \qty{48.8}{m} mất một thế năng
$$ gh = \qty{9.81}{m/s^2} \times \qty{48.8}{m} = \qty{479}{J/kg} . $$
Dưới chân thác, năng lượng này đi vào nước mà không có nhiệt lượng nào. Cần \qty{4186}{J} để một kilôgam nước ấm lên \qty{1}{K}, nên
$$ \Delta T = \frac{\qty{479}{J/kg}}{\qty{4186}{J/(kg.K)}} = \qty{0.11}{K} . $$

*Kiểm tra.* Một phần năm độ Fahrenheit là $0{,}2/1{,}8 = \qty{0.11}{K}$, nên ước lượng của Joule đứng vững. Khối lượng bị triệt tiêu, nên một dòng nước nhỏ hay cả con sông đều ấm lên như nhau. Nhiệt kế khó mà phát hiện được độ ấm lên này, vì bụi nước, sự bay hơi và không khí làm nhiệt độ của sông thay đổi nhiều hơn thế.
:::

::: check chk:hwk-joule
1. Vì sao Joule gắn các cánh cố định trong bình, xen giữa các cánh quay?
2. Trong một lần đo bức xạ, bánh guồng đứng yên mà nước vẫn ấm lên một chút. Năng lượng đó từ đâu tới, và Joule làm gì với số đọc ấy?
3. Hai quả nặng, mỗi quả \qty{13.1}{kg}, rơi \qty{1.60}{m}, hai mươi lần. Tìm công mà trọng lực thực hiện lên chúng, với $g = \qty{9.81}{m/s^2}$.
4. Công đó đi vào \qty{6.30}{kg} nước. Với \qty{4186}{J/(kg.K)}, nước ấm lên bao nhiêu?
5. Độ lệch chuẩn của 40 lần đo của Joule là \qty{1.8}{\%}. Tìm độ bất định của trung bình. Sự ngẫu nhiên trong các số đọc có giải thích được khoảng chênh \qty{0.7}{\%} so với giá trị ngày nay không?
6. Thác nước phải cao bao nhiêu để nước của nó ấm lên \qty{1}{K}?
:::
