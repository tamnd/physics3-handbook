---
title: Mômen quán tính
source: content/S15-energy-momentum-and-rotation/11-rolling-and-inertia/index.md
source_hash: "3df6c6f8"
translator: agent
reviewed_by: ""
---

::: figure fig:moi-opening {fig=s15-11-opening width=0.9}
Bốn vật ở đỉnh một tấm ván, mỗi vật trong một làn riêng: lon đầy, lon rỗng, quả cầu đặc và vòng. Hãy nhìn xem khối lượng của mỗi vật nằm ở đâu.
:::

Kê một đầu tấm ván lên chồng sách rồi đặt bốn vật ở đỉnh ván, @fig:moi-opening. Đó là một lon đầy đồ uống, một lon rỗng cùng cỡ, một quả cầu đặc bằng cao su và một vòng. Vòng có thể là một cuộn băng dính. Thả cả bốn vật cùng lúc, và chúng lăn xuống cạnh nhau. Lon đầy chứa khoảng \qty{330}{g} đồ uống trong vỏ lon khoảng \qty{15}{g}. Vậy lon đầy nặng gấp hơn hai mươi lần lon rỗng. Nhiều người nghĩ rằng vật nặng nhất sẽ thắng mọi cuộc đua kiểu này. Tuy vậy, khối lượng của bốn vật không quyết định thứ tự về đích. Vì sao lon đầy thắng lon rỗng trong cuộc đua?

Ở Chương 9, mômen lực là nguyên nhân làm vật quay, còn Chương 10 mô tả chính chuyển động quay. Chương này nối hai điều đó với nhau. @sec:moi-mass-and-place cho thấy vật khó quay khi khối lượng của nó ở xa trục quay, và đặt tên cho tính chất này. @sec:moi-shapes cho giá trị của tính chất đó với vòng, đĩa, quả cầu và thanh. @sec:moi-second-law nối mômen lực với gia tốc góc, như định luật 2 Newton nối lực với gia tốc. @sec:moi-rolling tìm tốc độ của vật lăn xuống mặt dốc, và trả lời câu hỏi về cuộc đua.

::: note {for=teachers}
Mục tiêu: không chỉ lượng khối lượng mà cả vị trí của khối lượng quyết định vật khó quay tới mức nào. Nhiều học sinh nghĩ rằng vật nặng hơn sẽ thắng cuộc đua lăn. Ngay cả sinh viên đã học chuyển động quay cũng thường chỉ nhớ rằng cách khối lượng phân bố là quan trọng. Họ không nhớ nó quan trọng như thế nào [@rimoldini2005]. Cách giúp: cho cả lớp biểu quyết trước khi học lí thuyết. Sau đó cho hai trụ đặc cùng kích thước đua với nhau, một bằng gỗ và một bằng thép. Tiếp theo cho lon đầy đua với lon rỗng, và để học sinh tự giải thích mỗi kết quả bằng lời của mình. Tiến hành phần Dự đoán dưới đây như một thí nghiệm biểu diễn tương tác [@sokoloff1997].
:::

## Mục tiêu

Sau chương này bạn có thể:

- nêu mômen quán tính phụ thuộc thế nào vào khối lượng và vào vị trí của khối lượng, và dùng bảng mômen quán tính;
- dùng $\tau_\text{net} = I\alpha$ cho bánh xe có vật treo ở đầu sợi dây;
- tìm động năng quay, và tốc độ của vật lăn không trượt;
- dự đoán thứ tự của cuộc đua lăn từ $I/(m r^2)$, và giải thích vì sao khối lượng không quyết định thứ tự đó.

## Bạn đã sẵn sàng chưa?

Mỗi câu hỏi dưới đây nêu chỗ bạn đã gặp ý của câu đó.

::: check chk:moi-ready
1. Lực \qty{12}{N} tác dụng vuông góc lên cờ lê, cách con ốc \qty{0.25}{m}. Tìm mômen của lực đối với con ốc. (@sec:trq-turning-effect)
2. Bánh xe bán kính \qty{0.30}{m} quay với tốc độ góc \qty{4.0}{rad/s} và nhanh dần với gia tốc góc \qty{2.0}{rad/s^2}. Tìm tốc độ của một điểm trên vành, và gia tốc tiếp tuyến của điểm đó. (@sec:rot-angular-velocity, @sec:rot-angular-acceleration)
3. Hòn đá \qty{0.50}{kg} rơi từ trạng thái đứng yên xuống \qty{0.80}{m}, bỏ qua lực cản của không khí. Tìm động năng và tốc độ của hòn đá ở cuối quãng rơi. (@sec:kpe-kinetic-energy, @sec:cen-mechanical-energy)
4. Hợp lực \qty{6.0}{N} tác dụng lên vật \qty{2.0}{kg}. Tìm gia tốc của vật. (@sec:snd-law)
5. Tìm $x$ dương thoả mãn $x^2 = 0{,}36$, và $x$ dương thoả mãn $3x^2 = 12$. (math3:S15, Chương 2)
:::

## Dự đoán

Hãy nhìn lại bốn vật ở @fig:moi-opening. Cả bốn vật bắt đầu từ trạng thái đứng yên ở cùng một độ cao, và mỗi vật đều lăn chứ không trượt. Xếp chúng theo thứ tự tới chân tấm ván. Viết ra thứ tự và lí do của bạn trước khi đọc tiếp; @sec:moi-rolling sẽ cho đáp án.
