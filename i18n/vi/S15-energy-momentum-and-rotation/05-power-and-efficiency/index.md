---
title: Công suất
source: content/S15-energy-momentum-and-rotation/05-power-and-efficiency/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

::: figure fig:pwr-opening {fig=s15-05-opening width=1}
Quảng cáo ô tô ghi công suất của động cơ, và vận động viên chạy nước rút cũng có công suất. Hãy so sánh hai tấm biển: cả hai đều cho năng lượng trong mỗi giây, tính bằng kilôoát.
:::

Quảng cáo ô tô ghi rằng động cơ có công suất \qty{110}{kW}, @fig:pwr-opening. Vận động viên chạy nước rút rời bàn đạp xuất phát cũng truyền năng lượng cho chuyển động của cơ thể mình. Trong giây đầu tiên, anh truyền năng lượng với công suất khoảng \qty{1.8}{kW}, như @sec:pwr-energy-per-time sẽ tìm ra. Con số trong quảng cáo không phải là lực, cũng không phải là năng lượng. Vậy công suất của động cơ ô tô là gì?

Chương này trả lời bằng năng lượng và thời gian. Công suất là năng lượng mà máy hay cơ thể truyền đi trong mỗi giây. Công suất cho biết công được thực hiện nhanh tới mức nào, chứ không cho biết bao nhiêu công. Mục đầu tiên đo công suất bằng oát, kilôoát và mã lực, và đo năng lượng trên hóa đơn tiền điện bằng kilôoát giờ. Mục thứ hai tìm công suất từ lực và tốc độ, rồi từ đó tìm tốc độ tối đa của ô tô. Sau đó bạn gặp hiệu suất, phần năng lượng mà máy trả ra dưới dạng công có ích. Trong bài thực hành, bạn đo công suất của chính mình khi leo cầu thang.

::: note {for=teachers}
Mục tiêu: công suất là tốc độ truyền năng lượng, tức năng lượng được truyền trong mỗi giây. Học sinh mang nghĩa đời thường của "công suất" vào lớp, hiểu nó là sức mạnh hay lực. Các em cũng nhầm kilôoát với kilôoát giờ. Cách giúp: cùng học sinh đọc nhãn của ấm đun nước và hóa đơn tiền điện. Hỏi các em số nào là công suất, số nào là năng lượng. Tổ chức cuộc thi leo cầu thang. Người leo chậm và người leo nhanh thực hiện cùng một công, chỉ khác nhau về thời gian. Hãy yêu cầu dự đoán bằng văn bản trước phần tốc độ tối đa ở @sec:pwr-force-times-velocity [@sokoloff1997].
:::

## Mục tiêu

Sau chương này bạn có thể:

- tìm công suất bằng năng lượng chia cho thời gian, tính bằng oát, và đổi giữa kilôoát và mã lực;
- dùng $P = Fv$ cho lực không đổi, và tìm tốc độ tối đa của ô tô từ công suất và lực cản;
- tìm hiệu suất của một máy và của một chuỗi máy;
- đo công suất của một người khi leo cầu thang, cùng độ bất định của phép đo.

## Bạn đã sẵn sàng chưa?

Mỗi câu hỏi dưới đây kiểm tra một ý ở một chương trước, và nêu chỗ bạn đã gặp ý đó. Hãy thử trả lời các câu hỏi. Câu nào sai, hãy đọc lại chỗ được nêu.

::: check chk:pwr-ready
1. Lực \qty{50}{N} đẩy cái hộp đi \qty{4.0}{m} theo hướng của lực. Tìm công của lực, tính bằng jun. (@sec:wrk-force-and-distance)
2. Nữ sinh \qty{50}{kg} leo cầu thang cao \qty{3.0}{m}. Tìm độ biến thiên thế năng trọng trường của em. (@sec:kpe-gravity)
3. Ô tô \qty{1000}{kg} chuyển động với tốc độ \qty{20}{m/s}. Tìm động năng của ô tô. (@sec:kpe-kinetic-energy)
4. Lực cản lên ô tô là $F_D = b v^2$ với $b = \qty{0.40}{kg/m}$. Tìm lực cản ở \qty{20}{m/s}. (@sec:drg-air-pushes)
5. Trong biểu đồ Sankey, bề rộng mỗi dải cho biết điều gì? (@sec:cen-energy-forms)
:::

## Dự đoán

Hai ô tô có cùng hình dạng, nên không khí đẩy lên chúng như nhau, @fig:pwr-predict. Động cơ của ô tô thứ hai có công suất gấp đôi ô tô thứ nhất. Ô tô thứ hai có tốc độ tối đa gấp đôi không? Hãy viết câu trả lời cùng lí do. Bạn sẽ tìm thấy đáp án ở @sec:pwr-force-times-velocity.

::: figure fig:pwr-predict {fig=s15-05-predict width=0.6}
Hai ô tô cùng hình dạng. Động cơ của ô tô ở dưới có công suất gấp đôi. Hãy dự đoán: tốc độ tối đa của ô tô này so với ô tô kia thế nào?
:::
