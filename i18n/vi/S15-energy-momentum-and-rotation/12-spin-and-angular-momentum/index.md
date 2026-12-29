---
title: Mômen động lượng
source: content/S15-energy-momentum-and-rotation/12-spin-and-angular-momentum/index.md
source_hash: "08687bda"
translator: agent
reviewed_by: ""
---

::: figure fig:amo-opening {fig=s15-12-opening width=0.9}
Vận động viên trượt băng xoay tròn trên một lưỡi giày, khi dang tay và khi khép tay. Hãy nhìn các mũi tên trên đầu: cùng một cơ thể quay quanh cùng một trục với hai tốc độ khác nhau.
:::

Một vận động viên trượt băng nghệ thuật bắt đầu vòng xoay trên mũi một lưỡi giày, hai tay dang thẳng sang hai bên, @fig:amo-opening. Vận động viên quay chậm cho tới khi khép hai tay vào ngực, và lúc đó vòng xoay nhanh lên hẳn. Khi hai tay dang ra lại, vòng xoay chậm đi. Không ai đẩy vận động viên, và mặt băng gần như không tạo lực bám. Nhiều người nghĩ rằng vòng xoay cần lực đẩy để duy trì, và cần lực đẩy để nhanh hơn. Vận động viên nhảy cầu trên không và con mèo rơi ngửa cũng dùng cùng một mẹo, dù không có gì để đẩy vào. Vì sao vận động viên trượt băng quay nhanh hơn khi khép tay?

Chương 6 và Chương 7 dùng động lượng, một đại lượng mà hệ kín giữ không đổi. Các chương 9 đến 11 mô tả chuyển động quay và nguyên nhân gây ra nó. Chúng cũng cho biết khó làm cho vật quay nhanh lên hay chậm lại tới mức nào. Chương này nối các ý đó với nhau. @sec:amo-angular-momentum định nghĩa mômen động lượng của vật đang quay và của vật nhỏ, rồi cho thấy mômen lực làm nó thay đổi ra sao. @sec:amo-conservation cho thấy mômen động lượng giữ không đổi khi không có mômen lực từ bên ngoài, kể cả khi vật thay đổi hình dạng. @sec:amo-spin-energy tìm động năng của vòng xoay. @sec:amo-earth dùng cùng định luật đó cho độ dài ngày và cho quỹ đạo của Trái Đất. @sec:amo-chair-lab đo hiệu ứng này tại nhà bằng một chiếc ghế xoay, hai chai nước và một điện thoại, và @sec:amo-misconceptions bàn về bốn quan niệm sai.

::: note {for=teachers}
Mục tiêu: mômen động lượng được bảo toàn khi không có mômen lực từ bên ngoài, kể cả khi vật thay đổi hình dạng. Nhiều học sinh nghĩ rằng vòng xoay cần lực đẩy để duy trì, và vòng xoay nhanh hơn cần lực đẩy từ đâu đó. Cách giúp: cho học sinh thấy hiệu ứng trước mọi phương trình. Một học sinh tình nguyện ngồi trên ghế xoay quay tự do, mỗi tay cầm một chai nước đầy, hai tay dang ra. Cho ghế quay chậm, rồi bảo học sinh đó kéo hai chai vào sát ngực. Ghế quay nhanh lên mà không cần ai đẩy, và chậm lại khi hai tay dang ra. Giữ cho ghế quay chậm, và để học sinh đó tự dừng ghế bằng chân. Để học sinh giải thích kết quả bằng lời của mình, rồi mới đưa ra các phương trình. Tiến hành phần Dự đoán dưới đây như một thí nghiệm biểu diễn tương tác [@sokoloff1997].
:::

## Mục tiêu

Sau chương này bạn có thể:

- tìm mômen động lượng của vật quay quanh một trục cố định, và của một vật nhỏ đối với một trục;
- nêu định luật bảo toàn mômen động lượng kèm điều kiện, và dùng cho vận động viên trượt băng, nhảy cầu, con mèo rơi và ghế xoay;
- giải thích vì sao động năng của vận động viên trượt băng tăng lên khi khép tay;
- dùng mômen động lượng để giải thích vì sao ngày dài ra rất chậm, và giải thích định luật thứ hai của Kepler.

## Bạn đã sẵn sàng chưa?

Mỗi câu hỏi dưới đây nêu chỗ bạn đã gặp ý của câu đó.

::: check chk:amo-ready
1. Lực \qty{20}{N} tác dụng vuông góc lên cánh cửa, cách bản lề \qty{0.40}{m}. Tìm mômen của lực đối với bản lề. (@sec:trq-turning-effect)
2. Bánh xe quay với tốc độ 60 rpm. Tìm vận tốc góc của bánh xe theo rad/s. (@sec:rot-angular-velocity)
3. Đĩa đặc \qty{4.0}{kg}, bán kính \qty{0.10}{m}, quay quanh trục của nó với \qty{10}{rad/s}. Tìm mômen quán tính và động năng quay của đĩa. (@sec:moi-shapes, @sec:moi-rolling)
4. Xe đẩy \qty{0.50}{kg} chuyển động với tốc độ \qty{2.0}{m/s}. Tìm động lượng của xe. Xe va vào một xe đẩy \qty{0.50}{kg} đang đứng yên, và hai xe dính vào nhau. Tìm tốc độ của hai xe ngay sau va chạm. (@sec:imp-momentum, @sec:mom-sticky)
5. Lực không đổi \qty{30}{N} kéo một cái thùng đi \qty{0.40}{m} dọc theo phương của lực. Tìm công của lực. (@sec:wrk-force-and-distance)
:::

## Dự đoán

Hãy nhìn lại @fig:amo-opening. Vận động viên khép tay và quay nhanh hơn, mà không có lực đẩy nào từ bên ngoài. Trong thay đổi này, vận động viên nhận thêm động năng, mất bớt động năng, hay giữ nguyên động năng? Nếu năng lượng thay đổi, hãy nói nó đến từ đâu hoặc đi về đâu. Viết ra câu trả lời và lí do của bạn trước khi đọc tiếp; @sec:amo-spin-energy sẽ cho đáp án.
