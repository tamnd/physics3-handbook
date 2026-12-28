---
title: An toàn
source: content/B1-physics-of-everyday-things/12-safety/index.md
source_hash: "a01deba0"
translator: agent
reviewed_by: ""
---

::: figure fig:saf-opening {fig=b1-12-opening width=1}
Một thử nghiệm va chạm: chiếc Toyota Camry đời 2018 đâm vào một bức tường bê tông cứng với tốc độ $\qty{57.09}{km/h}$, thử nghiệm số 10146 của NHTSA [@nhtsa10146]. (a) Năm khung hình vẽ đúng tỉ lệ theo chuyển động đo được của khoang xe: lúc chạm tường, và sau đó 20, 40, 60 và $\qty{74}{ms}$. Đầu xe bị bẹp, ngắn lại $\qty{0.74}{m}$, và khoang xe dừng lại ở $\qty{74}{ms}$. (b) Gia tốc hãm của khoang xe và của ngực hình nộm ở ghế lái, tính theo đơn vị $g$. Ngực bắt đầu chậm lại muộn hơn, dừng muộn hơn, và đạt cực đại khoảng 39 $g$.
:::

Một chiếc ô tô lao vào bức tường bê tông với tốc độ $\qty{57}{km/h}$. Các camera tốc độ cao quay lại cảnh đó, và các gia tốc kế ghi chuyển động của xe và của hai hình nộm ngồi trong xe. Chỉ trong $\qty{74}{ms}$, chưa bằng một cái chớp mắt, chiếc xe dừng hẳn. Đầu xe gập lại, ngắn đi $\qty{0.74}{m}$, còn khoang xe phía sau gần như giữ nguyên hình dạng. Hình nộm ở ghế lái lao về phía trước, ép vào dây an toàn và túi khí, rồi dừng lại sau xe khoảng $\qty{14}{ms}$. Đầu của nó không va vào vật cứng nào. Các phép thử của chiếc xe đánh giá nguy cơ cho cái đầu ấy bằng một con số, 140, so với giới hạn 700 [@mga2017camry]. @fig:saf-opening cho thấy cú va chạm.

Với chiếc xe và với hình nộm, cú va chạm kéo dài gần như nhau, chừng một phần mười giây. Điều làm nên khác biệt là quãng đường. Chiếc xe dừng lại từ $\qty{57}{km/h}$ trên $\qty{0.74}{m}$, còn hình nộm trên khoảng một mét. Một cái đầu không đội mũ bảo hiểm va vào tường sẽ dừng lại trong vài milimét. Vậy câu hỏi của chương này là: vì sao mũ bảo hiểm có tác dụng, khi nó chỉ thêm vào vài xentimét?

Câu trả lời chạy suốt cả chương. Lực làm một vật dừng lại bằng động năng của vật chia cho quãng đường mà vật dừng trên đó. Kéo dài quãng đường bao nhiêu lần thì lực giảm đi bấy nhiêu lần. Ta bắt đầu với quãng đường mà xe cần để dừng trước khi va vào bất cứ thứ gì, và vì sao quãng đường ấy tăng theo bình phương tốc độ. Rồi ta cho xe dừng trong một bức tường, và xem vùng biến dạng, dây an toàn và túi khí kéo dài cú dừng như thế nào. Sau đó ta cho một cái đầu dừng lại, và xem vài xentimét xốp biến hàng trăm $g$ thành chừng một trăm $g$ ra sao. Cuối cùng ta cho một cơ thể đang rơi dừng lại, rồi xét nhiều vụ va chạm cùng lúc, để thấy tốc độ quyết định nguy cơ tử vong thế nào.

## Mục tiêu

Sau chương này bạn có thể:

- tính quãng đường dừng từ thời gian phản ứng và gia tốc hãm khi phanh, và giải thích vì sao nó tăng theo bình phương tốc độ;
- tìm tốc độ một chiếc xe va vào chướng ngại vật khi nó chạy nhanh hơn một chút lúc đầu, và giải thích vì sao tốc độ va chạm tăng nhanh như vậy;
- dùng xung lượng (M1) và công để giải thích vì sao vùng biến dạng làm giảm lực lên xe: cùng một độ biến thiên động lượng trên một quãng đường dài hơn;
- đọc xung va chạm đo được trong một thử nghiệm va chạm, tìm gia tốc hãm trung bình và cực đại, và theo dõi hình nộm thắt dây an toàn bên trong xe;
- giải thích mũ bảo hiểm như một lớp xốp bị nén bẹp, và tìm gia tốc hãm cực đại của cái đầu khi có và khi không có mũ;
- tính chỉ số chấn thương đầu của một xung, và đọc chỉ số HIC đo được trong một thử nghiệm va chạm;
- tìm lực trung bình khi tiếp đất từ độ cao và quãng dừng, và giải thích vì sao khuỵu gối, lăn người và nền mềm giúp giảm lực;
- đọc đường cong nguy cơ của người đi bộ cùng các khoảng tin cậy của nó, và giải thích vì sao một mẫu gồm những vụ va chạm nặng nhất thổi phồng nguy cơ;
- dùng mô hình lũy thừa để ước lượng số người chết trên một con đường thay đổi thế nào theo tốc độ trung bình;
- thử các mặt đỡ bị nén dưới một quả trứng rơi, và dự đoán độ cao an toàn lớn nhất từ lực đo được.

## Bạn đã sẵn sàng chưa?

Chương này dùng các phương trình của chuyển động có gia tốc không đổi, định lí biến thiên động lượng, động năng và công. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được ghi sau câu hỏi.

::: check chk:saf-ready
1. Một chiếc xe đang chạy với tốc độ $\qty{14}{m/s}$ thì phanh với gia tốc hãm $\qty{7.0}{m/s^2}$ cho tới khi dừng. Xe đi được bao xa trong lúc phanh? (M1, @eq:const-a-speed)
2. Một chiếc xe khối lượng $\qty{1500}{kg}$ giảm tốc độ từ $\qty{15}{m/s}$ về không trong $\qty{0.10}{s}$. Xung lượng tác dụng lên xe và lực trung bình là bao nhiêu? (M1, @der:impulse-momentum)
3. Động năng của một người nặng $\qty{70}{kg}$ chuyển động với tốc độ $\qty{50}{km/h}$ là bao nhiêu? (M1, @def:kinetic-energy)
4. Một quả bóng rơi không vận tốc đầu từ độ cao $\qty{1.5}{m}$. Bỏ qua không khí, tốc độ của nó khi chạm đất là bao nhiêu? (M1, @ex:fall-speed)
:::

## Dự đoán

Hai chiếc xe chạy song song trên một con phố, một chiếc với tốc độ $\qty{50}{km/h}$ và một chiếc với tốc độ $\qty{60}{km/h}$. Một đứa trẻ bước ra đường phía trước, và cả hai người lái cùng phanh một lúc. Chiếc xe chạy $\qty{50}{km/h}$ dừng lại cách đứa trẻ một bước chân. Trước khi đọc tiếp, hãy viết ra dự đoán của bạn: chiếc xe kia tới chỗ đứa trẻ với tốc độ bao nhiêu? Gần $\qty{10}{km/h}$, gần $\qty{25}{km/h}$, hay hơn $\qty{40}{km/h}$? Hãy đoán thêm một điều. Mũ bảo hiểm xe đạp có lớp xốp dày khoảng $\qty{3}{cm}$. Khi ngã xuống mặt đường, lớp xốp làm lực cực đại lên đầu giảm đi. Nó giảm khoảng 2 lần, khoảng 3 lần hay khoảng 20 lần? @sec:saf-stopping trả lời câu hỏi thứ nhất, và @sec:saf-helmets trả lời câu hỏi thứ hai.
