---
title: Công
source: content/S15-energy-momentum-and-rotation/02-work-done-by-a-force/index.md
source_hash: "68f5acfa"
translator: agent
reviewed_by: ""
---

::: figure fig:wrk-opening {fig=s15-02-opening width=1}
Người khuân vác xách túi \qty{15}{kg}, đi đều bước. (a) Dọc theo sân ga nằm ngang dài \qty{40}{m}. (b) Lên cầu thang cao \qty{6.0}{m}. Trong mỗi phần, mũi tên đặc là lực đẩy lên của bàn tay tác dụng lên túi. Mũi tên rỗng là độ dịch chuyển của túi.
:::

Người khuân vác ở nhà ga xách túi \qty{15}{kg} đi dọc sân ga nằm ngang dài \qty{40}{m}, @fig:wrk-opening. Anh đi đều bước và giữ túi ở cùng độ cao suốt quãng đường. Rồi anh leo lên cầu thang cao \qty{6.0}{m}. Lên tới nơi, tay anh mỏi, còn chân mỏi hơn. Theo cách nói hằng ngày, anh đã tốn nhiều công sức ở cả hai đoạn đường. Vật lí dùng chữ "công" với nghĩa hẹp hơn. Vật lí chỉ hỏi một điều với mỗi lực: điểm đặt của lực có dịch chuyển dọc theo lực không? Ở đoạn đường nào, người khuân vác đã thực hiện công lên túi?

Chương này định nghĩa công của lực. Trước hết là lực hướng dọc theo chuyển động: khi đó công bằng lực nhân quãng đường, tính bằng jun. Sau đó lực xiên góc so với chuyển động, và côsin ở @sec:fan-sine-cosine chọn ra phần lực được tính vào công. Công của lực có thể dương, bằng không hoặc âm. Bạn cộng công của mọi lực tác dụng lên vật và tìm được công của hợp lực. Lực thay đổi khi vật chuyển động, như lực kéo của lò xo, có công bằng diện tích dưới đồ thị. Trong bài thực hành, bạn kéo túi sách lên tấm ván và so sánh công này với công nâng túi lên. Công là bước đầu tiên tới năng lượng, chủ đề của Chương 3.

::: note {for=teachers}
Mục tiêu: công là sự truyền năng lượng bằng lực qua độ dịch chuyển. Công là số có dấu, và thuộc về một lực tác dụng lên một vật. Học sinh mang tới nghĩa hằng ngày của chữ "công": công là sức lực bỏ ra. Người giữ yên túi nặng, hay xách túi đi qua phòng, thì tốn nhiều công sức. Vật lí giữ chữ này nhưng thu hẹp nghĩa, và sự va chạm giữa hai nghĩa là trở ngại chính của chương. Cách giúp: với mỗi lực trong danh sách, hãy hỏi điểm đặt của lực có dịch chuyển dọc theo lực không. Hãy yêu cầu dự đoán bằng văn bản trước mỗi ví dụ mẫu [@sokoloff1997]. Luôn nêu tên vật và lực trong mỗi câu: "công của sợi dây lên xe trượt tuyết", không bao giờ chỉ nói "công". Công sức bỏ ra mà không sinh công vẫn là có thật, và phần cuối của @sec:wrk-force-and-distance cho biết nó đi đâu.
:::

## Mục tiêu

Sau chương này bạn có thể:

- tìm công của lực không đổi hướng dọc theo độ dịch chuyển, tính bằng jun;
- dùng $W = F d\cos\theta$, và nói được khi nào công của lực dương, bằng không hoặc âm;
- cộng công của mọi lực tác dụng lên vật, và chứng tỏ tổng này bằng công của hợp lực;
- chứng tỏ công của trọng lực lên vật được nâng lên độ cao $h$ không phụ thuộc vào đường đi;
- tìm công bằng diện tích dưới đồ thị lực theo quãng đường, với lò xo và với lực đẩy thay đổi.

## Bạn đã sẵn sàng chưa?

Mỗi câu hỏi dưới đây kiểm tra một ý ở Tập S14 hoặc ở Chương 1, và nêu chỗ bạn đã gặp ý đó. Hãy thử trả lời các câu hỏi. Câu nào sai, hãy đọc lại chỗ được nêu.

::: check chk:wrk-ready
1. Tìm trọng lượng của túi \qty{15}{kg}. (@sec:wgt-weight)
2. Sợi dây kéo với lực \qty{80}{N}, chếch lên \qty{25}{°} so với sàn nằm ngang. Tìm thành phần của lực kéo dọc theo sàn. (@sec:fan-components)
3. Cái hộp có trọng lượng \qty{50}{N} trượt trên sàn nằm ngang với $\mu_k = 0{,}40$. Tìm lực ma sát trượt tác dụng lên hộp. (@sec:frc-friction)
4. Lò xo có $k = \qty{150}{N/m}$. Lực bằng bao nhiêu thì làm lò xo giãn \qty{0.040}{m}? (@sec:spr-hooke)
5. Xe đẩy tăng tốc đều từ trạng thái đứng yên tới \qty{4.0}{m/s} trong \qty{2.0}{s}. Dùng diện tích dưới đồ thị vận tốc theo thời gian để tìm quãng đường xe đi được. (@sec:acc-area)
:::

## Dự đoán

Hãy nhìn lại đoạn đường nằm ngang, @fig:wrk-predict. Túi dịch chuyển \qty{40}{m} dọc theo sân ga. Bàn tay đẩy túi lên với lực bằng trọng lượng của túi, và túi không lên cao hay xuống thấp. Trên đoạn đường nằm ngang, lực đẩy của bàn tay có thực hiện công lên túi không? Hãy viết "có" hoặc "không" cùng lí do, rồi tìm đáp án ở @sec:wrk-force-and-distance.

::: figure fig:wrk-predict {fig=s15-02-predict width=0.6}
Túi trên sân ga nằm ngang. Mũi tên đặc là lực đẩy lên của bàn tay tác dụng lên túi. Mũi tên rỗng là độ dịch chuyển của túi dọc theo sân ga. Hãy dự đoán: lực đẩy có thực hiện công lên túi không?
:::
