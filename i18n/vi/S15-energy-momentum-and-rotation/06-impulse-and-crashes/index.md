---
title: Xung lượng
source: content/S15-energy-momentum-and-rotation/06-impulse-and-crashes/index.md
source_hash: "52d4ffde"
translator: agent
reviewed_by: ""
---

::: figure fig:imp-opening {fig=s15-06-opening width=1}
Ô tô trong thử nghiệm va chạm trực diện, trước và sau khi đâm vào tường chắn cứng. Hãy nhìn phần đầu xe được tô màu, tức vùng biến dạng. Sau thử nghiệm, phần này bị gập lại, và đường nét đứt cho biết đầu xe trước đó ở đâu.
:::

Trong một thử nghiệm va chạm, chiếc Toyota Camry \qty{1719}{kg} lao vào tường chắn cứng với tốc độ \qty{57.09}{km/h}, @fig:imp-opening [@nhtsa10146]. Chỉ trong một phần nhỏ của giây, ô tô dừng lại và đầu xe gập lại. Sau thử nghiệm, đầu xe bị ép ngắn đi \qty{0.518}{m}, khoảng một phần mười chiều dài \qty{4.896}{m} của xe. Các kĩ sư đã cố ý thiết kế để đầu xe gập lại như thế. Vì sao ô tô bị bẹp lại giữ an toàn cho người bên trong tốt hơn ô tô cứng?

Chương này trả lời bằng động lượng và xung lượng. Động lượng là khối lượng của vật nhân với vận tốc của vật, nên vật nặng và nhanh có động lượng lớn. Mục đầu tiên đo động lượng và viết định luật 2 Newton theo động lượng. Mục thứ hai đưa vào xung lượng, tức lực nhân với thời gian lực tác dụng. Xung lượng làm thay đổi động lượng của vật. Mục thứ ba dùng ý này để giải thích vùng biến dạng, túi khí và mũ bảo hiểm.

::: note {for=teachers}
Mục tiêu: cùng một độ biến thiên động lượng, nếu xảy ra trong thời gian dài hơn, thì cần lực nhỏ hơn. Nhiều học sinh mang tới lớp ý nghĩ rằng ô tô càng cứng càng an toàn, vì ô tô cứng ít bị hư hại hơn. Cách giúp: thả một quả trứng đựng trong túi ni lông xuống sàn cứng. Rồi thả một quả trứng khác trong túi lên tấm vải do hai học sinh cầm lỏng tay. Trước đó, hãy yêu cầu mỗi học sinh viết ra dự đoán, như trong thí nghiệm biểu diễn tương tác [@sokoloff1997]. Hai quả trứng có cùng độ biến thiên động lượng, chỉ khác nhau ở thời gian dừng lại. Khung Dự đoán dưới đây đặt cùng câu hỏi đó cho ô tô.
:::

## Mục tiêu

Sau chương này bạn có thể:

- tìm động lượng của vật dưới dạng vectơ;
- phát biểu định luật 2 Newton dưới dạng tốc độ biến thiên động lượng;
- tìm xung lượng của lực từ $F_\text{avg}\Delta t$ và từ diện tích dưới đồ thị lực theo thời gian, và dùng $\mathbf{J} = \Delta\mathbf{p}$;
- dùng xung lượng để giải thích vùng biến dạng, túi khí, mũ bảo hiểm và việc khuỵu gối khi tiếp đất.

## Bạn đã sẵn sàng chưa?

Mỗi câu hỏi dưới đây kiểm tra một ý ở một chương trước, và nêu chỗ bạn đã gặp ý đó. Hãy thử trả lời các câu hỏi. Câu nào sai, hãy đọc lại chỗ được nêu.

::: check chk:imp-ready
1. Chiều dương hướng về phía đông. Một nữ vận động viên chạy về phía tây với tốc độ \qty{4.0}{m/s}. Hãy cho biết vận tốc của cô, kèm theo dấu. (@sec:vel-average)
2. Vận tốc của ô tô tăng từ \qty{10}{m/s} lên \qty{25}{m/s} trong \qty{5.0}{s}. Tìm gia tốc trung bình của ô tô. (@sec:acc-changing-velocity)
3. Ô tô \qty{1200}{kg} có gia tốc \qty{3.0}{m/s^2}. Tìm hợp lực tác dụng lên ô tô. (@sec:snd-law)
4. Tìm diện tích tam giác có đáy \qty{6.0}{cm} và chiều cao \qty{4.0}{cm}. Rồi tìm diện tích hình chữ nhật dài \qty{6.0}{cm} và cao \qty{2.0}{cm}. (@sec:wrk-graphs)
5. Quả bóng \qty{0.50}{kg} chuyển động với tốc độ \qty{6.0}{m/s}. Tìm động năng của quả bóng. (@sec:kpe-kinetic-energy)
:::

## Dự đoán

Hai ô tô cùng khối lượng lao vào cùng một tường chắn cứng với cùng tốc độ, @fig:imp-predict. Đầu của ô tô phía trên cứng, nên ô tô này dừng lại trong thời gian ngắn. Đầu của ô tô phía dưới gập lại, nên ô tô này dừng lại lâu hơn. Thời gian dừng dài hơn có làm lực lên ô tô nhỏ hơn không? Hãy viết câu trả lời cùng lí do. Bạn sẽ tìm thấy đáp án ở @sec:imp-crashes.

::: figure fig:imp-predict {fig=s15-06-predict width=0.6}
Hai ô tô cùng khối lượng chạy với cùng tốc độ vào tường chắn cứng. Ô tô phía trên có đầu xe cứng, còn ô tô phía dưới có vùng biến dạng. Hãy dự đoán: ô tô nào chịu lực lớn hơn?
:::
