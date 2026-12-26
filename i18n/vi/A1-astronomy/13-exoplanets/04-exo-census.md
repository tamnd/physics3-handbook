---
title: Cuộc điều tra
source: content/A1-astronomy/13-exoplanets/04-exo-census.md
source_hash: 5e9294a2
translator: agent:m1ch08
reviewed_by: ""
---

Mỗi phương pháp dễ dàng tìm ra một số hành tinh và bỏ sót những hành tinh khác. Vì thế danh sách mọi hành tinh đã biết không phải là một mẫu công bằng của các hành tinh đang tồn tại. Muốn biết loại hành tinh nào phổ biến, ta phải đọc cuộc điều tra cùng với các thiên lệch của những phương pháp đã tạo ra nó.

## Kho lưu trữ

Kho lưu trữ Ngoại hành tinh của NASA giữ danh sách mọi hành tinh đã được xác nhận, cùng các tính chất đo được của chúng [@akeson2013; @christiansen2025]. Cuốn sách giữ một bản sao lấy ngày 23 tháng 12 năm 2026, trong `data/A1/exoplanet-archive/`. Bản sao liệt kê 6488 hành tinh. Trong số đó, 4803 hành tinh được tìm ra nhờ lần đi qua, 1207 nhờ sự lắc lư, 296 nhờ vi thấu kính và 99 nhờ chụp ảnh. Đo thời điểm của sao xung tìm ra 8, và vị trí trên bầu trời tìm ra 17. Còn 58 hành tinh được tìm ra bằng những cách khác, phần lớn từ độ lệch thời điểm của các lần đi qua và các lần che khuất. Đến cuối năm 2000 mới chỉ biết 46 hành tinh, và đến cuối năm 2010 là 498. Kepler và TESS mang lại phần lớn số còn lại.

@fig:exo-census-mass vẽ khối lượng của mỗi hành tinh theo chu kì của nó, tô màu theo phương pháp đã tìm ra nó. @fig:exo-census-radius vẽ bán kính theo chu kì cho các hành tinh có lần đi qua. Các hành tinh của Hệ Mặt Trời được đánh dấu để so sánh. Hãy bật từng phương pháp một trong hình động, và xem mỗi phương pháp lấp đầy góc riêng của nó.

::: figure fig:exo-census-mass {fig=a1-13-census-mass width=1 interactive=exo-census}
Khối lượng của mỗi hành tinh đã xác nhận có khối lượng đo được, tổng cộng 2987 hành tinh, theo chu kì của nó, trên các trục logarit, tô màu theo phương pháp đã tìm ra nó. Với các hành tinh chỉ được tìm ra nhờ sự lắc lư, khối lượng là khối lượng tối thiểu. Một hành tinh, với chu kì khoảng một triệu năm, nằm ngoài mép phải. Các chữ cái đánh dấu các hành tinh của Hệ Mặt Trời. Dữ liệu: Kho lưu trữ Ngoại hành tinh của NASA, ngày 23 tháng 12 năm 2026 [@christiansen2025].
:::

::: figure fig:exo-census-radius {fig=a1-13-census-radius width=1}
Bán kính của mỗi hành tinh tìm ra nhờ lần đi qua theo chu kì của nó, trên các trục logarit, với các hành tinh của Hệ Mặt Trời được đánh dấu. Dữ liệu: cùng kho lưu trữ như @fig:exo-census-mass [@christiansen2025].
:::

## Các Sao Mộc nóng

Ở góc trên bên trái của @fig:exo-census-mass có một đám Sao Mộc nóng, với khối lượng gần bằng Sao Mộc và chu kì vài ngày. Trong 43 hành tinh tìm ra nhờ sự lắc lư trước năm 2001, có 10 hành tinh có chu kì ngắn hơn 10 ngày. Vậy những hành tinh như thế có phổ biến không? Không. Một cuộc đếm cẩn thận quanh các ngôi sao gần giống Mặt Trời chỉ thấy một Sao Mộc nóng ở khoảng 1 phần trăm số sao [@wright2012]. Chúng được tìm ra sớm như vậy vì cả sự lắc lư lẫn lần đi qua đều ưu ái chúng.

Hãy so sánh một Sao Mộc nóng với chính Sao Mộc, về sự lắc lư. Chu kì vài ngày của nó chỉ cần vài đêm để quan sát hết, còn chu kì của Sao Mộc dài 12 năm. Theo @eq:exo-k, bán biên độ của nó lớn hơn theo căn bậc ba của tỉ số các chu kì. Với khối lượng của Sao Mộc và chu kì 4 ngày, công thức cho $\qty{128}{m/s}$ thay vì $\qty{12.5}{m/s}$. Về lần đi qua, xác suất của nó là 1 trên 11 thay vì 1 trên 1100, và nó đi qua cứ vài ngày một lần. Một cuộc khảo sát vài tháng có thể bắt được mười lần đi qua của nó, mà không bắt được lần nào của Sao Mộc.

## Thung lũng bán kính

Phần lớn các hành tinh Kepler tìm ra đều nhỏ hơn Sao Hải Vương, có bán kính bằng bốn lần Trái Đất. Hệ Mặt Trời không có hành tinh nào có kích thước giữa Trái Đất và Sao Hải Vương. Thế nhưng những hành tinh như vậy lại phổ biến nhất trong thiên hà. Năm 2017 Benjamin Fulton và các cộng sự đo bán kính của các ngôi sao của Kepler chính xác hơn, và nhờ đó đo được bán kính các hành tinh của chúng [@fulton2017]. Họ thấy một thung lũng giữa 1,5 và 2 lần bán kính Trái Đất. Gần 1,8 lần bán kính Trái Đất, số hành tinh chỉ bằng khoảng một nửa so với ở mỗi bên (@fig:exo-valley).

Khoảng trống ấy chia các hành tinh nhỏ thành hai loại. Bên dưới nó là các siêu Trái Đất, làm bằng đá và sắt. Bên trên nó là các tiểu Hải Vương, có một lõi bọc trong một lớp hiđrô và heli dày. Nguyên nhân có thể nhất là nhiệt của ngôi sao. Ở gần ngôi sao, những hành tinh ban đầu có một lớp khí mỏng sẽ mất lớp khí ấy, và co lại xuống dưới khoảng trống.

::: figure fig:exo-valley {fig=a1-13-valley width=0.8}
Số hành tinh trong các khoảng bán kính, với 900 hành tinh của Kepler có ngôi sao được đo tốt trong mẫu của @fulton2017. Thung lũng nằm giữa 1,5 và 2 lần bán kính Trái Đất. Dữ liệu: VizieR, danh mục J/AJ/154/109.
:::

## Các thiên lệch

Mỗi phương pháp thấy một phần khác nhau của mặt phẳng trong @fig:exo-census-mass:

- sự lắc lư tìm ra các hành tinh nặng ở gần, vì $K$ tăng theo $m$ và theo $1/P^{1/3}$, và dữ liệu phải phủ vài chu kì;
- lần đi qua tìm ra các hành tinh lớn ở gần, vì xác suất là $R_\star/a$, và một cuộc tìm kiếm cần ít nhất hai hay ba lần đi qua;
- chụp ảnh tìm ra các hành tinh khổng lồ trẻ ở xa, cách ngôi sao của chúng hàng chục au;
- vi thấu kính tìm ra các hành tinh ở 1 đến 10 au, quanh những ngôi sao mờ ở xa;
- vị trí trên bầu trời tìm ra các hành tinh khổng lồ ở xa, vì $\alpha$ tăng theo $a$.

Một Trái Đất trên quỹ đạo một năm quanh một ngôi sao giống Mặt Trời là khó đối với tất cả các phương pháp. Nó cho sự lắc lư $\qty{0.09}{m/s}$ và độ sâu của lần đi qua 84 phần triệu. Lần đi qua của nó đến mỗi năm một lần, với xác suất 1 trên 215. Những hành tinh như nó hiếm trong cuộc điều tra không phải vì chúng hiếm, mà vì chúng khó tìm.

## Hành tinh phổ biến đến mức nào?

Để đếm xem hành tinh phổ biến đến mức nào, các nhà thiên văn hiệu chỉnh các thiên lệch. Với lần đi qua, họ chia mỗi hành tinh cho xác suất của nó, $R_\star/a$, và cho xác suất cuộc tìm kiếm bắt được nó. Vi thấu kính cho một con số riêng, gần như không mắc các thiên lệch của những phương pháp kia. Trung bình nó tìm thấy hơn một hành tinh cho mỗi ngôi sao của thiên hà [@cassan2012]. Có hành tinh là quy luật, chứ không phải ngoại lệ.

Hành tinh nhỏ phổ biến hơn hành tinh lớn, và tiểu Hải Vương phổ biến nhất. Bao nhiêu ngôi sao giống Mặt Trời có một hành tinh cỡ Trái Đất có thể giữ nước lỏng? Từ dữ liệu của Kepler, Steve Bryson và các cộng sự tìm được từ 0,4 đến 0,6 hành tinh như thế cho mỗi ngôi sao [@bryson2021]. Mới chỉ thấy vài hành tinh như vậy, nên mỗi con số không chắc chắn tới khoảng hai lần. Mục sau hỏi một hành tinh như thế cần những gì.

::: check chk:exo-census
1. Vì sao phần lớn hành tinh trong kho lưu trữ được tìm ra nhờ lần đi qua, khi chỉ một phần nhỏ các hành tinh có lần đi qua?
2. Một Sao Mộc nóng có chu kì 4 ngày, còn Sao Mộc có chu kì 11,86 năm. Tìm tỉ số các bán biên độ của chúng, với cùng khối lượng quanh cùng một ngôi sao.
3. Loại hành tinh nào nằm ở mỗi bên của thung lũng bán kính?
4. Vì sao tỉ phần Sao Mộc nóng trong kho lưu trữ lớn hơn tỉ phần của chúng trong số các ngôi sao?
:::
