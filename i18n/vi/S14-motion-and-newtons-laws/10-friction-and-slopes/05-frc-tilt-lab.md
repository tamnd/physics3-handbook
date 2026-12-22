---
title: "Thực hành: khi nào vật trượt?"
source: content/S14-motion-and-newtons-laws/10-friction-and-slopes/05-frc-tilt-lab.md
source_hash: "333b7766"
translator: agent
reviewed_by: ""
---

Ở @sec:frc-on-a-slope, @eq:frc-slip cho biết vật đứng yên trên mặt dốc bắt đầu trượt khi tỉ số $h/d$ của mặt dốc đạt tới $\mu_s$. Bài thực hành này dùng quy tắc đó để đo $\mu_s$ ở nhà, với tấm ván, quyển sách và cây thước. Bạn nâng tấm ván từ từ, và đọc $h$ và $d$ đúng lúc quyển sách bắt đầu trượt. Ba bề mặt cho ba hệ số ma sát. Vật nặng có khối lượng gấp đôi kiểm tra câu trả lời của bạn cho ô Dự đoán ở đầu chương.

## Bài thực hành

::: lab lab:frc-tilt-board (Quyển sách trên tấm ván nghiêng) {kind=home kit=kitchen}
*Mục tiêu.* Đo hệ số ma sát nghỉ $\mu_s$ giữa bìa sách và ba bề mặt, kèm độ bất định. Kiểm tra xem vật nặng có khối lượng gấp đôi có bắt đầu trượt ở độ nghiêng khác không.

*Dụng cụ.* Tấm ván cứng, phẳng, dài khoảng \qty{1}{m}, chẳng hạn một tấm kệ. Một quyển sách bìa cứng, và quyển thứ hai cùng loại. Thước kẻ và thước dây. Một tờ giấy và khăn lau bát bằng vải bông, với băng dính để dán chúng phẳng trên tấm ván. Một quyển sách nặng để chặn chân tấm ván. Sổ và bút. Điện thoại có ốp có thể thay cho quyển sách.

*Lắp đặt.* @fig:frc-lab-setup vẽ cách lắp đặt. Đặt tấm ván trên mặt bàn nằm ngang, chân ván tựa vào quyển sách nặng. Đo chiều dài $L$ của tấm ván dọc theo mặt dưới của nó. Đặt quyển sách gần giữa tấm ván, gáy sách hướng xuống dốc.

::: figure fig:frc-lab-setup {fig=s14-10-lab-setup width=0.9}
Cách lắp đặt bài thực hành. Mũi tên chỉ chỗ bạn nâng đầu trên của tấm ván, thật từ từ. Lúc sách trượt, thước dựng đứng cho độ cao $h$ của mặt dưới tấm ván. Thước dây trên mặt bàn cho cạnh đáy $d$.
:::

*Các bước.*

1. Trước khi bắt đầu, hãy ghi dự đoán của bạn. Trên bề mặt nào quyển sách bắt đầu trượt ở độ nghiêng nhỏ nhất? Hai quyển sách có trượt ở độ nghiêng nhỏ hơn một quyển không?
2. Nâng đầu trên của tấm ván từ từ, khoảng một xentimét mỗi giây, và quan sát quyển sách.
3. Khi quyển sách bắt đầu trượt, dừng lại và giữ yên tấm ván. Đọc độ cao $h$ ở đầu trên, và cạnh đáy $d$ từ chân ván tới điểm nằm dưới đầu trên.
4. Kiểm tra hai số đọc: $h^2 + d^2$ phải gần bằng $L^2$ (@sec:frc-slope-parts). Nếu không, hãy đọc lại.
5. Đặt quyển sách lại chỗ cũ, và chờ khoảng \qty{10}{s} trước mỗi lần nâng mới. Làm tất cả năm lần trượt.
6. Dán tờ giấy phẳng trên tấm ván, và làm năm lần trượt. Rồi làm như vậy với khăn lau bát.
7. Bỏ tờ giấy và khăn ra. Dán hai quyển sách chồng lên nhau, rồi làm năm lần trượt trên mặt gỗ trần.
8. Với mỗi lần trượt, tìm $h/d$. Với mỗi loạt năm lần, tìm trung bình, khoảng biến thiên và độ bất định, như ở @sec:msr-how-sure.

::: safety
Nâng tấm ván từ từ, phía trên bề mặt mềm như tấm thảm hay cái gối. Sẵn sàng đỡ quyển sách hay điện thoại trước khi nó rơi khỏi đầu dưới. Giữ ngón tay tránh xa chân tấm ván, nơi nó có thể kẹp tay vào vật chặn.
:::
:::

Hãy viết dự đoán trước, trước lần trượt đầu tiên. Có những lớp học mà học sinh viết dự đoán trước mỗi thí nghiệm ngắn về lực và chuyển động. Ở đó các em học được nhiều hơn so với giờ giảng thông thường [@sokoloff1997].

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng. Máy tính tạo ra chúng để cho thấy bài thực hành này cho kết quả ra sao. Máy lấy tấm ván dài \qty{1.000}{m}. Với bìa sách, máy lấy hệ số ma sát 0,35 trên gỗ, 0,45 trên giấy và 0,60 trên vải. Đó là các giá trị điển hình của những bề mặt này. Từ lần trượt này sang lần khác, máy thay đổi hệ số ma sát khoảng 0,015, như bề mặt thật thay đổi theo từng chỗ. Máy cộng vào mỗi số đọc $h$ và $d$ độ phân tán khoảng \qty{2}{mm}. Số đọc của chính bạn sẽ khác.

Bảng thứ nhất cho năm lần trượt trên mặt gỗ trần. Mỗi cặp số đọc đều qua phép kiểm tra ở bước 4: $\sqrt{h^2 + d^2}$ nằm trong khoảng từ \qty{0.997}{m} tới \qty{1.000}{m}.

| lần trượt | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| $h$ (m) | 0,310 | 0,318 | 0,339 | 0,333 | 0,329 |
| $d$ (m) | 0,951 | 0,946 | 0,940 | 0,940 | 0,943 |
| $h/d$ | 0,326 | 0,336 | 0,361 | 0,354 | 0,349 |

Năm tỉ số trên gỗ không bằng nhau. Tỉ số nào là $\mu_s$? Không tỉ số riêng lẻ nào cả. Trung bình của năm tỉ số là giá trị tốt nhất, và nửa khoảng biến thiên của chúng cho độ bất định, @ex:frc-lab-mu.

Bảng thứ hai cho tỉ số $h/d$ của cả bốn loạt, với trung bình và kết quả của mỗi loạt, và @fig:frc-lab-slips vẽ chúng.

| loạt | lần 1 | lần 2 | lần 3 | lần 4 | lần 5 | trung bình | $\mu_s$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| gỗ | 0,326 | 0,336 | 0,361 | 0,354 | 0,349 | 0,345 | $0{,}35 \pm 0{,}02$ |
| giấy | 0,476 | 0,473 | 0,451 | 0,434 | 0,437 | 0,454 | $0{,}45 \pm 0{,}02$ |
| vải | 0,602 | 0,610 | 0,625 | 0,588 | 0,581 | 0,601 | $0{,}60 \pm 0{,}02$ |
| gỗ, hai quyển sách | 0,363 | 0,370 | 0,346 | 0,335 | 0,337 | 0,350 | $0{,}35 \pm 0{,}02$ |

::: figure fig:frc-lab-slips {fig=s14-10-lab-slips width=0.9}
Tỉ số $h/d$ ở mỗi lần trượt, với ba bề mặt và với hai quyển sách trên gỗ (số đọc mô phỏng). Các chấm là năm lần trượt của mỗi loạt, và đoạn thẳng cắt ngang chúng là trung bình. Thanh bên phải mỗi loạt là kết quả kèm độ bất định. Hãy so sánh hai loạt trên gỗ.
:::

::: example ex:frc-lab-mu (Hệ số ma sát với gỗ, kèm độ bất định)
Tìm $\mu_s$ giữa bìa sách và mặt gỗ, kèm độ bất định, từ năm lần trượt của bảng thứ nhất.

*Ước lượng.* Năm tỉ số nằm trong khoảng từ 0,33 tới 0,36. Vậy $\mu_s$ gần 0,35, và chính xác tới khoảng 0,02.

*Kết quả.* Tổng của năm tỉ số là 1,726, nên trung bình của chúng là $1{,}726 / 5 = 0{,}3452$. Tỉ số lớn nhất là 0,361 và nhỏ nhất là 0,326, nên khoảng biến thiên là 0,035. Nửa khoảng biến thiên là 0,0175, làm tròn thành 0,02. Làm tròn trung bình tới cùng hàng thập phân:
$$ \mu_s = 0.35 \pm 0.02 . $$

Kiểm tra: $h$ và $d$ đều tính bằng mét, nên tỉ số của chúng không có đơn vị, đúng như hệ số ma sát phải thế. Trung bình nằm giữa tỉ số nhỏ nhất và tỉ số lớn nhất.
:::

## Bài thực hành cho thấy điều gì

Ba bề mặt cho ba hệ số ma sát khác nhau, 0,35, 0,45 và 0,60, và không có hai khoảng nào chồng lên nhau. Trên vải, quyển sách đứng yên được ở độ nghiêng lớn hơn nhiều so với trên gỗ. Vậy cái gì quyết định độ nghiêng lúc trượt? Cặp bề mặt quyết định nó: hệ số ma sát thuộc về cặp bề mặt, như @sec:frc-friction đã nói.

Hai quyển sách trên gỗ cho $\mu_s = 0{,}35 \pm 0{,}02$, cùng kết quả với một quyển. Hai trung bình chênh nhau 0,005, nhỏ hơn nhiều so với độ bất định. Vậy vật nặng có khối lượng gấp đôi bắt đầu trượt ở cùng độ nghiêng, và điều này trả lời ô Dự đoán ở đầu chương. @eq:frc-slip cho biết vì sao. Với khối lượng gấp đôi, thành phần của trọng lượng dọc theo mặt dốc và lực ma sát nghỉ cực đại đều tăng gấp đôi. Tỉ số của chúng giữ nguyên, và độ nghiêng lúc trượt cũng vậy.

Các lần trượt phân tán khoảng 0,02 theo $h/d$, vì bìa sách và tấm ván không giống nhau ở mọi chỗ. Có bốn hiệu ứng có thể làm mọi lần trượt của một loạt lệch theo cùng một kiểu. Chúng là sai số hệ thống, và làm thêm nhiều lần trượt cũng không loại bỏ được.

- Bạn thấy sách trượt muộn, nên tấm ván được nâng thêm một chút trước khi bạn dừng. Khi đó $h$ quá lớn, và $\mu_s$ cũng vậy. Hãy nâng từ từ, và dừng ngay khi quyển sách nhích nhẹ lần đầu.
- Mặt bàn không nằm ngang cộng độ nghiêng của nó vào tấm ván. Đặt viên bi lên mặt bàn: trên bàn nằm ngang, viên bi nằm yên ở chỗ bạn đặt.
- Tấm ván bị cong dưới quyển sách không phải mặt dốc thẳng. Khi đó $h$ và $d$ không cho độ nghiêng ngay dưới quyển sách. Hãy dùng tấm ván cứng.
- Lực ma sát nghỉ tăng một chút theo thời gian quyển sách nằm yên trên tấm ván [@persson2000]. Bước 5 giữ thời gian này gần như nhau cho mọi lần trượt.

Điện thoại có ốp cũng đo được độ nghiêng bằng công cụ đo độ nghiêng của phyphox [@staacks2018]. Công cụ này cho góc, không cho $h$ và $d$. Tập S15 chỉ cách đổi góc thành cùng tỉ số $h/d$ đó.

::: check chk:frc-tilt-lab
1. Ở một lần trượt trên tấm ván dài \qty{1.000}{m}, $h = \qty{0.400}{m}$ và $d = \qty{0.916}{m}$. Kiểm tra các số đọc với $L$, và tìm $\mu_s$.
2. Năm lần trượt của điện thoại trên tấm lót chuột cho $h/d$ = 0,52, 0,55, 0,49, 0,53 và 0,51. Viết $\mu_s$ kèm độ bất định.
3. Trên tấm ván dài \qty{1.000}{m}, một người bạn đọc được $h = \qty{0.35}{m}$ và $d = \qty{0.90}{m}$. Chứng tỏ rằng một trong hai số đọc bị sai.
4. Lần nào bạn cũng thấy sách trượt muộn một chút, và tấm ván được nâng thêm một chút. $\mu_s$ của bạn quá lớn hay quá nhỏ? Làm thêm nhiều lần trượt có giúp được không?
5. Quyển sách thứ hai đặt trên quyển thứ nhất làm trọng lượng trên tấm ván tăng gấp đôi. Giải thích vì sao nó không làm thay đổi $h/d$ lúc trượt.
:::
