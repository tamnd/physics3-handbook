---
title: Bài tập
source: content/S15-energy-momentum-and-rotation/05-power-and-efficiency/exercises.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số kèm đơn vị, với số chữ số có nghĩa mà dữ liệu cho phép. Trên Trái Đất lấy $g = \const{g}$. Bỏ qua không khí, trừ khi bài nói khác. Với mã lực, lấy $\qty{1}{hp} = \qty{746}{W}$, như ở @sec:pwr-energy-per-time. Trước khi tìm một công suất, hãy gọi tên hệ và cách năng lượng đi vào hay đi ra khỏi hệ. Rồi nêu điều mà đáp số của bạn bỏ qua.

## Năng lượng trong một đơn vị thời gian

::: exercise exr:pwr-lift (Thang máy không có đối trọng) {level=1 kind=computation}
Buồng thang máy \qty{800}{kg}, tính cả tải, đi lên \qty{24}{m} với tốc độ không đổi trong \qty{16}{s}. Thang máy này không có đối trọng, và có thể bỏ qua ma sát trong giếng thang. Lấy hệ là buồng thang và Trái Đất, còn dây cáp ở bên ngoài hệ. (a) Tìm độ tăng thế năng trọng trường của hệ. (b) Tìm công suất trung bình mà dây cáp truyền cho buồng thang, tính bằng kilôoát và bằng mã lực. (c) Tìm tốc độ của buồng thang, và kiểm tra công suất của bạn bằng $P = F v$.
:::

::: exercise exr:pwr-bill (Thiết bị nào tốn tiền nhất?) {level=1 kind=context}
Một gia đình có ba thiết bị chạy mỗi ngày. Ấm đun nước nhận \qty{2.0}{kW}, tổng cộng \qty{15}{min} mỗi ngày. Tủ lạnh nhận \qty{150}{W}, và động cơ của tủ chạy tổng cộng \qty{8.0}{h} mỗi ngày. Ti vi nhận \qty{120}{W} trong \qty{5.0}{h} mỗi ngày. Giá điện là 20 xu cho mỗi kW h. (a) Tìm năng lượng mà mỗi thiết bị nhận trong một ngày, tính bằng kilôoát giờ. (b) Tìm năng lượng của cả ba thiết bị trong 30 ngày, tính bằng kilôoát giờ và bằng megajun, và tìm tiền điện. (c) Thiết bị nào có công suất lớn nhất, và thiết bị nào nhận nhiều năng lượng nhất? Giải thích sự khác nhau trong một câu. (d) Tìm công suất trung bình của cả ba thiết bị gộp lại trong cả ngày.
:::

::: exercise exr:pwr-horsepower (Hai loại mã lực) {level=2 kind=computation}
Các hãng ô tô ghi công suất bằng hai đơn vị cũ. Mã lực mét (PS) là công suất nâng \qty{75}{kg} với tốc độ không đổi \qty{1}{m/s}, với giá trị chuẩn $g = \const{g_n}$. Mã lực (hp) là 550 foot nhân pound-lực trong mỗi giây. Một foot bằng \qty{0.3048}{m}, và một pound-lực bằng \qty{4.448}{N}. (a) Đổi 1 PS ra oát. (b) Đổi 1 hp ra oát, và so sánh với giá trị ở @sec:pwr-energy-per-time. (c) 1 hp lớn hơn 1 PS bao nhiêu phần trăm? (d) Một động cơ cho \qty{90}{kW}. Hãy ghi công suất của động cơ bằng PS và bằng hp. Sự khác nhau có quan trọng trong quảng cáo ghi công suất với hai chữ số có nghĩa không?
:::

::: exercise exr:pwr-phone (Điện thoại trong một năm) {level=2 kind=estimation}
Hãy ước lượng tiền điện để sạc điện thoại trong một năm. Pin đầy chứa khoảng \qty{15}{W h}, tức năng lượng mà công suất \qty{15}{W} truyền đi trong một giờ. Giả sử mỗi ngày sạc đầy một lần. Giả sử bộ sạc và pin giữ được 80 phần trăm năng lượng lấy từ ổ cắm. Giá điện là 20 xu cho mỗi kW h. (a) Đổi năng lượng của pin đầy ra jun. (b) Tìm năng lượng lấy từ ổ cắm mỗi ngày và mỗi năm, tính bằng kilôoát giờ. (c) Tìm tiền điện trong một năm. (d) Với cùng năng lượng đó, bạn đun được ấm nước của @ex:pwr-kettle bao nhiêu lần, mỗi lần \qty{0.10}{kW h}? (e) Tìm công suất trung bình lấy từ ổ cắm trong một ngày. Nêu hai điều mà ước lượng của bạn bỏ qua.
:::

::: exercise exr:pwr-bolt-splits (Công suất của Bolt, từng chặng một) {level=2 kind=data}
Graubner và Nixdorf cho thời gian từng chặng \qty{10}{m} khi Bolt lập kỉ lục thế giới ở Berlin năm 2009 [@graubner2011, Table A]. Mỗi thời gian chính xác tới \qty{0.02}{s}. Tính từ tiếng súng, anh qua mốc 10 m lúc \qty{1.88}{s}, mốc 20 m lúc \qty{2.88}{s} và mốc 30 m lúc \qty{3.78}{s}. Anh đạp rời bàn đạp xuất phát \qty{0.146}{s} sau tiếng súng. Lấy hệ là Bolt, với khối lượng \qty{94}{kg} như ở @ex:pwr-bolt, và bỏ qua gió. (a) Tìm tốc độ trung bình và động năng của anh từ 10 m tới 20 m, và từ 20 m tới 30 m. (b) Lấy mỗi động năng ở giữa khoảng thời gian của nó, như @ex:pwr-bolt đã làm. Ví dụ đó tìm được $K = \qty{1563}{J}$ lúc \qty{0.867}{s} sau cú đạp. Tìm công suất trung bình truyền vào động năng giữa điểm giữa thứ nhất và điểm giữa thứ hai. Tìm cả công suất đó giữa điểm giữa thứ hai và điểm giữa thứ ba. (c) Về sau, anh chạy từ 50 m tới 60 m mất \qty{0.82}{s}, và từ 60 m tới 70 m mất \qty{0.81}{s}. Tìm độ biến thiên động năng của anh giữa hai chặng này. Mỗi thời gian chặng 10 m có độ bất định tới \qty{0.04}{s}. Dữ liệu có cho thấy được độ biến thiên này không? (d) Lực cản của không khí lấy năng lượng từ anh, và cơ của anh phải bù lại phần đó. Lấy $F_D = b v^2$ với $b = \qty{0.30}{kg/m}$, gần bằng giá trị của người đi xe đạp ngồi thẳng (@sec:drg-air-pushes). Tìm công suất để thắng lực cản từ 60 m tới 70 m, và so sánh với các đáp số của bạn ở (b).
:::

## Lực nhân vận tốc

::: exercise exr:pwr-crane (Cần cẩu nâng vật với tốc độ không đổi) {level=2 kind=computation}
Cần cẩu xây dựng nâng vật \qty{1200}{kg} với tốc độ không đổi \qty{0.50}{m/s}, @fig:pwr-exr-crane. Bỏ qua khối lượng của móc và dây cáp. Ở (a) và (b), lấy hệ là vật. (a) Tìm lực căng của dây cáp. (b) Tìm công suất mà dây cáp truyền cho vật. (c) Tìm thời gian nâng vật lên \qty{30}{m}, và công của dây cáp trong thời gian đó. Kiểm tra công đó bằng độ tăng $U_g$ của vật và Trái Đất. (d) Động cơ của cần cẩu có hiệu suất 0,80. Tìm công suất mà động cơ nhận vào. (e) Với cùng công suất truyền cho vật, cần cẩu nâng vật \qty{600}{kg} nhanh tới mức nào?
:::

::: figure fig:pwr-exr-crane {fig=s15-05-exr-crane width=0.6}
Cần cẩu của @exr:pwr-crane. Dây cáp nâng vật \qty{1200}{kg} với tốc độ không đổi \qty{0.50}{m/s}.
:::

::: exercise exr:pwr-tow (Dây kéo trên dốc trượt tuyết) {level=2 kind=computation}
Dây kéo kéo người trượt tuyết \qty{70}{kg} lên dốc nghiêng \qty{15}{°}, với tốc độ không đổi \qty{2.5}{m/s}, @fig:pwr-exr-tow. Sợi dây kéo cô với lực \qty{250}{N}, chếch lên \qty{20}{°} so với mặt dốc. (a) Lấy hệ là người trượt tuyết, và tìm công suất của lực kéo của sợi dây. (b) Giờ lấy hệ là người trượt tuyết, tuyết và Trái Đất, còn sợi dây ở bên ngoài hệ. Tìm độ tăng $U_g$ trong mỗi giây. (c) Động năng của cô giữ nguyên. Phần còn lại của công suất của sợi dây đi đâu? Tìm độ lớn của phần đó, và lực ma sát của tuyết ứng với phần đó. (d) Đường dây kéo dài \qty{400}{m}. Tìm năng lượng mà sợi dây truyền trong một lượt kéo.
:::

::: figure fig:pwr-exr-tow {fig=s15-05-exr-tow width=0.8}
Dây kéo của @exr:pwr-tow. Sợi dây kéo người trượt tuyết với lực \qty{250}{N}, chếch lên \qty{20}{°} so với mặt dốc. Dốc nghiêng \qty{15}{°} so với phương nằm ngang.
:::

::: exercise exr:pwr-rolling (Lực cản lăn và tốc độ tối đa) {level=3 kind=derivation}
@ex:pwr-topspeed đã bỏ qua lực cản lăn của lốp. Xét ô tô có $b = \qty{0.40}{kg/m}$ và lực cản lăn $F_r = \qty{300}{N}$ không đổi theo tốc độ. Ô tô chạy trên đường nằm ngang với tốc độ không đổi $v$. (a) Chứng tỏ rằng công suất ở bánh xe là $P = F_r v + b v^3$. (b) Tìm công suất ở \qty{25}{m/s} và ở \qty{50}{m/s}. Ở mỗi tốc độ, phần nào của công suất dùng để thắng lực cản của không khí? (c) Tìm tốc độ mà ở đó lực cản lăn bằng lực cản của không khí. (d) Bánh xe nhận \qty{50}{kW}. Tìm tốc độ tối đa với 3 chữ số có nghĩa bằng cách thử dần. So sánh tốc độ đó với \qty{50.0}{m/s} của @ex:pwr-topspeed. (e) Chỉ khi lực cản của không khí lớn hơn hẳn $F_r$, tốc độ tối đa mới tăng theo căn bậc ba của công suất. Giải thích vì sao.
:::

## Hiệu suất

::: exercise exr:pwr-pump (Bơm nước lên bồn) {level=2 kind=computation}
Máy bơm điện nhận \qty{400}{W} và có hiệu suất 0,60. Máy bơm đưa \qty{1500}{kg} nước từ giếng lên bồn trên mái nhà, cao hơn \qty{12}{m}. Bỏ qua động năng của nước. (a) Tìm độ tăng $U_g$ của nước và Trái Đất. (b) Tìm công suất có ích đầu ra của máy bơm. (c) Tìm thời gian bơm đầy bồn, tính bằng phút. (d) Tìm điện năng mà máy bơm nhận vào, tính bằng jun và bằng kilôoát giờ. (e) Phần còn lại của năng lượng này đi đâu?
:::

::: exercise exr:pwr-ebike (Sạc xe đạp điện) {level=2 kind=computation}
@fig:pwr-exr-ebike theo dõi năng lượng của xe đạp điện từ ổ cắm tới bánh xe, vẽ theo tỉ lệ. Bộ sạc giữ được 90 phần trăm năng lượng mà nó nhận vào. Pin trả lại 95 phần trăm năng lượng nạp vào pin. Động cơ điện biến 80 phần trăm năng lượng đầu vào thành công ở bánh xe. (a) Tìm hiệu suất của cả chuỗi. (b) Với mỗi \qty{1000}{J} từ ổ cắm, tìm năng lượng hao phí ở mỗi bước, và năng lượng có ích. (c) Bộ sạc tốt hơn giữ được 95 phần trăm. Tìm hiệu suất mới của chuỗi. (d) Với bộ sạc ban đầu, người đạp xe dùng \qty{200}{W} ở bánh xe trong \qty{1.0}{h}. Tìm năng lượng lấy từ ổ cắm, tính bằng kilôoát giờ. Tìm cả tiền điện, với giá 20 xu cho mỗi kW h.
:::

::: figure fig:pwr-exr-ebike {fig=s15-05-exr-ebike width=0.9}
Biểu đồ Sankey của @exr:pwr-ebike, vẽ theo tỉ lệ. Năng lượng từ ổ cắm đi qua bộ sạc, pin và động cơ điện. Mỗi bước hao phí một phần năng lượng dưới dạng nhiệt năng.
:::

::: exercise exr:pwr-perpetual (Cỗ máy tự sạc) {level=2 kind=context}
Một nhà phát minh đưa ra bản thiết kế ở @fig:pwr-exr-perpetual. Pin chạy động cơ điện, động cơ điện quay máy phát điện, và máy phát điện sạc lại pin. Cô khẳng định rằng cỗ máy sẽ chạy mãi mãi và còn thắp sáng được đèn. Động cơ điện có hiệu suất 0,90, máy phát điện có hiệu suất 0,85. Pin trả lại 0,95 năng lượng nạp vào pin. (a) Tìm hiệu suất của một vòng đi hết chu trình. (b) Lúc đầu pin có \qty{1000}{J}. Tìm năng lượng còn lại sau một vòng. Sau bao nhiêu vòng thì còn lại ít hơn một nửa? (c) Giả sử mỗi bước có hiệu suất bằng 1. Khi đó cỗ máy có quay mãi được không, và có thắp sáng được đèn không? Hãy dùng định luật bảo toàn năng lượng.
:::

::: figure fig:pwr-exr-perpetual {fig=s15-05-exr-perpetual width=0.7}
Bản thiết kế của @exr:pwr-perpetual. Pin chạy động cơ điện, và động cơ điện quay máy phát điện. Máy phát điện sạc pin và thắp sáng đèn.
:::

## Bài thực hành

::: exercise exr:pwr-long-climb (Ba tầng thay cho một) {level=3 kind=data}
Trong @lab:pwr-stairs, thời gian giới hạn kết quả. Vì vậy Minh đo thời gian một lần leo dài hơn: ba tầng cầu thang, tổng cộng 48 bậc bằng nhau. Minh đo một bậc cao \qty{0.165}{m}, chính xác tới \qty{1}{mm}. Cân đọc tới \qty{0.5}{kg} cho khối lượng của Minh là \qty{62.0}{kg}. Năm lần leo với nhịp đều cho các số đọc mô phỏng \qty{24.52}{s}, \qty{24.58}{s}, \qty{24.03}{s}, \qty{23.69}{s} và \qty{23.56}{s}. (a) Tìm độ cao của lần leo và độ tăng $U_g$ của Minh và Trái Đất. (b) Viết thời gian kèm độ bất định theo quy tắc ở @sec:msr-how-sure. (c) Tìm công suất của Minh, kèm độ bất định do thời gian. (d) Tìm độ bất định phần trăm của khối lượng, của bậc thang và của thời gian. Giờ đây đại lượng nào giới hạn kết quả? Cho công suất với cả ba độ bất định cộng lại, trong trường hợp xấu nhất. (e) Vì sao một lần leo mười tầng cầu thang sẽ không đo được cùng công suất?
:::

## Các quan niệm sai

::: exercise exr:pwr-claims (Đúng hay sai?) {level=1 kind=context}
Hãy nói mỗi khẳng định đúng hay sai, và sửa lại mỗi khẳng định sai. (a) "Lò sưởi \qty{2.0}{kW} của tôi dùng \qty{2.0}{kW} mỗi giờ." (b) "Vận động viên cử tạ giữ yên \qty{150}{kg} trên đầu thì truyền công suất cho thanh tạ." (c) "Với bộ ròng rọc, tôi nâng \qty{100}{kg} lên \qty{1.0}{m} bằng lực kéo \qty{250}{N}. Vậy bộ ròng rọc trả ra nhiều năng lượng hơn năng lượng tôi đưa vào." Trong trường hợp này, sợi dây dịch chuyển \qty{4.0}{m}. (d) "Vận động viên chạy \qty{55}{kg} leo dốc với tốc độ không đổi. Động năng của cô giữ nguyên, nên cô không truyền công suất nào." Cô lên cao \qty{0.20}{m} mỗi giây.
:::
