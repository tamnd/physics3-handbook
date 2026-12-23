---
title: Ma sát và mặt dốc
source: content/S14-motion-and-newtons-laws/10-friction-and-slopes/index.md
source_hash: "7378780b"
translator: agent
reviewed_by: ""
---

::: figure fig:frc-opening {fig=s14-10-opening width=1}
Quyển sách trên tấm ván, một đầu tấm ván được nâng lên mỗi lúc một cao. (a) Độ nghiêng nhỏ: quyển sách đứng yên. (b) Độ nghiêng lớn hơn: quyển sách vẫn đứng yên. (c) Độ nghiêng rất lớn: quyển sách trượt xuống. Hãy nhìn xem ở (a) và (b) vật nào chạm vào quyển sách: chỉ có tấm ván.
:::

Đặt quyển sách lên tấm ván và nâng từ từ một đầu tấm ván, như ở @fig:frc-opening. Trong một lúc, quyển sách vẫn nằm yên, dù Trái Đất luôn kéo nó xuống. Rồi tới một độ nghiêng nào đó, nó bắt đầu trượt và nhanh dần xuống dọc tấm ván. Chỉ có tấm ván chạm vào quyển sách, nên tấm ván phải giữ nó bằng một lực dọc theo bề mặt ván. Tới một độ nghiêng nào đó, lực này không còn đủ. Điều gì quyết định độ nghiêng ấy, và nó có phụ thuộc vào quyển sách không?

Chương này trả lời bằng lực ma sát, lực mà bề mặt tác dụng dọc theo chính nó. Chương bắt đầu trên sàn nằm ngang, với cái hộp mà bạn đẩy. Lực đẩy nhỏ không làm hộp chuyển động, vì lực ma sát của sàn tăng lên bằng lực đẩy, tới một giới hạn. Tiếp theo, chương tách trọng lượng của vật trên mặt dốc thành hai thành phần: dọc theo mặt dốc và vuông góc với mặt dốc. Tam giác đồng dạng cho cả hai thành phần từ chiều dài, chiều cao và cạnh đáy của mặt dốc. Với các thành phần này và các định luật chuyển động, bạn tìm được độ nghiêng làm quyển sách trượt. Sau đó chương xét lực ma sát trên mặt đường. Cuối chương là bài thực hành đo lực ma sát bằng tấm ván nghiêng.

::: note {for=teachers}
Mục tiêu: lực ma sát nghỉ lớn đúng bằng mức cần để ngăn sự trượt, tới một giới hạn. Học sinh thường mang tới hai ý sai: lực ma sát luôn bằng $\mu F_N$, và lực ma sát luôn ngược chiều chuyển động của vật. Cách giúp: dùng lực kế kéo khối gỗ dọc theo mặt bàn, bắt đầu từ không. Khối gỗ đứng yên trong khi số chỉ tăng dần, rồi bỗng giật về phía trước. Hãy hỏi lực ma sát lên quyển sách nằm yên trên mặt bàn nằm ngang, khi không có gì khác đẩy nó. Câu trả lời là không. Hãy cho học sinh làm phần Dự đoán ngay trong bài đầu, theo kiểu thí nghiệm biểu diễn tương tác [@sokoloff1997]. Force Concept Inventory [@hestenes1992], một bài kiểm tra khái niệm lực, có câu hỏi về cái hộp được đẩy trên sàn với tốc độ đều. Các câu này cho thấy cả lớp có cân bằng lực đẩy với lực ma sát hay không.
:::

## Mục tiêu

Sau chương này bạn có thể:

- phân biệt lực ma sát nghỉ với lực ma sát trượt, và tìm hướng của mỗi lực;
- giải thích vì sao lực ma sát nghỉ bằng lực đẩy cho tới một giới hạn, và tìm giới hạn $\mu_s F_N$;
- tìm lực ma sát trượt bằng $\mu_k F_N$, và nêu các điều kiện để mô hình này đúng;
- tìm các thành phần của trọng lượng dọc theo và vuông góc với mặt dốc, từ chiều dài, chiều cao và cạnh đáy;
- tìm độ nghiêng làm vật trên mặt dốc bắt đầu trượt, và gia tốc của vật khi trượt;
- tìm lực đẩy làm vật đi lên mặt dốc với tốc độ đều;
- tìm hệ số ma sát từ chuyển động phanh của ô tô trên đường nằm ngang;
- đo hệ số ma sát nghỉ bằng tấm ván nghiêng, kèm độ bất định.

## Bạn đã sẵn sàng chưa?

Chương này dùng hợp lực ở Chương 6 và định luật 2 ở Chương 7. Chương cũng dùng giản đồ lực ở Chương 8 và phản lực pháp tuyến ở Chương 9. Định lí Pythagoras lấy từ Chương 5. Hãy thử trả lời các câu hỏi. Câu nào sai, hãy đọc lại phần được nêu sau câu hỏi đó.

::: check chk:frc-ready
1. Cái hộp \qty{5.0}{kg} nằm yên trên sàn nằm ngang. Tìm trọng lượng của hộp và phản lực pháp tuyến của sàn lên hộp. (@sec:wgt-normal)
2. Xe trượt tuyết chuyển động thẳng với tốc độ đều, trong khi sợi dây kéo nó về phía trước với \qty{40}{N}. Hợp lực tác dụng lên xe trượt tuyết bằng bao nhiêu? (@sec:inr-equilibrium)
3. Xe đẩy \qty{2.0}{kg} chịu hợp lực \qty{3.0}{N}. Tìm gia tốc của xe. (@sec:snd-law)
4. Hai cạnh ngắn của tam giác vuông dài \qty{0.60}{m} và \qty{0.80}{m}. Tìm cạnh dài nhất. (@sec:tdm-pythagoras)
5. Thùng hàng được đẩy dọc theo sàn nằm ngang. Vẽ giản đồ lực của thùng hàng. (@sec:trd-fbd)
:::

## Dự đoán

Đặt một quyển sách lên tấm ván. Trên tấm ván thứ hai cùng loại, đặt hai quyển sách cùng loại, quyển này chồng lên quyển kia. Nâng từ từ và cùng lúc một đầu của hai tấm ván, như ở @fig:frc-predict. Chồng hai quyển sách trượt ở độ nghiêng nhỏ hơn, bằng hay lớn hơn độ nghiêng của quyển sách đơn? Hãy viết câu trả lời và lí do, rồi tìm đáp án ở @sec:frc-on-a-slope.

::: figure fig:frc-predict {fig=s14-10-predict width=0.9}
Hai tấm ván cùng loại, được nâng từ từ và cùng lúc. (a) Một quyển sách. (b) Hai quyển sách cùng loại, quyển này chồng lên quyển kia. Hãy dự đoán bên nào bắt đầu trượt trước khi độ nghiêng tăng.
:::
