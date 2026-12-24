---
title: Kelvin và Clausius
source: content/T1-thermal-physics/07-the-second-law/02-sdl-statements.md
source_hash: "5f3c609c"
translator: agent
reviewed_by: ""
---

Biển chứa một kho nội năng khổng lồ. Một con tàu có thể lấy nhiệt từ nước biển quanh nó, biến nhiệt ấy thành công làm quay chân vịt, và để lại sau lưng một vệt nước lạnh hơn đôi chút. Nguyên lí thứ nhất cho phép con tàu ấy, vì không có năng lượng nào sinh ra từ hư không, vậy sao chưa ai đóng được nó? Cỗ máy kiểu này được gọi là *động cơ vĩnh cửu loại hai*. Loại một tạo ra năng lượng từ hư không nên vi phạm nguyên lí thứ nhất, còn loại hai vi phạm một định luật khác.

## Hai phát biểu

Kelvin và Clausius tìm ra định luật ấy vào quãng năm 1850, mỗi người đi từ một phía. Kelvin xét các động cơ, còn Clausius xét dòng nhiệt. Hai phát biểu của họ cùng có mấy chữ quan trọng: *kết quả duy nhất*.

::: law law:sdl-second-law (Nguyên lí thứ hai của nhiệt động lực học) {evidence=lab:sdl-peltier}
**Nguyên lí thứ hai của nhiệt động lực học** giới hạn các quá trình mà nguyên lí thứ nhất cho phép. Nó có hai dạng cổ điển.

**Phát biểu Kelvin**: không thể có quá trình nào mà kết quả duy nhất là lấy nhiệt từ một nguồn nhiệt và biến hoàn toàn thành công.

**Phát biểu Clausius**: không thể có quá trình nào mà kết quả duy nhất là nhiệt truyền từ một vật lạnh hơn sang một vật nóng hơn.
:::

Con tàu vi phạm phát biểu Kelvin: nó lấy nhiệt từ một nguồn nhiệt duy nhất là biển, và biến hết thành công. @fig:sdl-violators a vẽ cỗ máy như thế. Phát biểu Kelvin là dạng mà Chương 6 đã dùng. Động cơ chạy theo chu trình phải nhả một phần nhiệt lượng cho một vật lạnh hơn, nên hiệu suất của nó nhỏ hơn 1.

Mấy chữ *kết quả duy nhất* gánh rất nhiều việc. Khí lí tưởng giãn nở ở nhiệt độ không đổi nhận nhiệt và biến hết thành công, như @ex:sdl-undo chạy ngược. Nhưng cuối cùng khí có thể tích lớn hơn, đó là kết quả thứ hai, và muốn dùng lại khí thì phải tốn công nén nó về. Tủ lạnh đúng là chuyển nhiệt từ bên trong lạnh ra căn bếp ấm hơn, nhưng nó cần điện năng, và đó cũng là kết quả thứ hai. Cả hai đều không vi phạm định luật.

::: figure fig:sdl-violators {fig=t1-07-violators width=1}
Hai cỗ máy mà nguyên lí thứ hai cấm, vẽ thành giản đồ năng lượng. (a) Cỗ máy trái với Kelvin lấy nhiệt lượng $Q$ từ một nguồn nhiệt duy nhất và cho ra toàn bộ dưới dạng công $W_\mathrm{out} = Q$. (b) Cỗ máy trái với Clausius lấy nhiệt lượng $Q$ từ nguồn lạnh và đưa cho nguồn nóng, không cần công.
:::

## Hai phát biểu nói cùng một điều

Thoạt nhìn, hai phát biểu nói về hai chuyện khác nhau, vì Kelvin nói về công còn Clausius chỉ nói về nhiệt. Làm sao mỗi phát biểu lại suy ra được từ phát biểu kia? Ta chứng minh bằng phản chứng. Cỗ máy trái với phát biểu này, ghép với cỗ máy bình thường, cho ra cỗ máy trái với phát biểu kia.

::: derivation der:sdl-equivalence (Phát biểu Kelvin và phát biểu Clausius tương đương)
*Nếu Clausius sai thì Kelvin sai.* Giả sử cỗ máy C chuyển nhiệt lượng $Q$ từ nguồn lạnh sang nguồn nóng, ngoài ra không có gì thay đổi. Cho một động cơ bình thường E chạy giữa hai nguồn ấy. Mỗi chu trình, E lấy $Q_\mathrm{h}$ từ nguồn nóng, sinh công $W_\mathrm{out}$ và nhả $Q_\mathrm{c}$ cho nguồn lạnh. Cho C chuyển đúng $Q = Q_\mathrm{c}$ ngược lên. Khi đó nguồn lạnh trở lại như lúc đầu. Nguồn nóng mất $Q_\mathrm{h} - Q_\mathrm{c}$, và cặp máy sinh công $W_\mathrm{out} = Q_\mathrm{h} - Q_\mathrm{c}$. Cặp máy lấy nhiệt từ một nguồn duy nhất và biến hết thành công, trái với Kelvin.

*Nếu Kelvin sai thì Clausius sai.* Giả sử cỗ máy K lấy nhiệt lượng $Q$ từ nguồn nóng và sinh công $W = Q$, ngoài ra không có gì thay đổi. Dùng công ấy chạy một tủ lạnh F giữa nguồn nóng và nguồn lạnh. F lấy $Q_\mathrm{c}$ từ nguồn lạnh và nhả $Q_\mathrm{c} + W$ cho nguồn nóng. Gộp lại, nguồn nóng nhận $Q_\mathrm{c} + W - Q = Q_\mathrm{c}$, nguồn lạnh mất $Q_\mathrm{c}$, và không còn công thừa. Cặp máy chuyển nhiệt từ lạnh sang nóng và không làm gì khác, trái với Clausius.

Vậy cỗ máy trái với một trong hai phát biểu cho ra cỗ máy trái với phát biểu kia. Nếu một phát biểu đúng thì phát biểu kia cũng đúng.
:::

::: lean der:sdl-equivalence
Lean kiểm tra phần lô-gic của phép suy ra này. Mỗi chu trình được viết bằng ba số: nhiệt lấy từ nguồn nóng, nhiệt lấy từ nguồn lạnh, và công. Lean giả thiết rằng các chu trình có thể cộng với nhau và nhân theo tỉ lệ, và rằng có một động cơ thường và một máy lạnh thường. Khi đó mỗi cách phát biểu suy ra được cách kia.
:::

@fig:sdl-joined vẽ hai cặp máy ghép, và hình động của nó cho bạn thay đổi công mà tủ lạnh cần, từ không có gì trở lên. Chừng nào tủ lạnh cần ít công hơn công mà động cơ sinh ra, cặp máy còn vi phạm phát biểu Kelvin.

::: figure fig:sdl-joined {fig=t1-07-joined width=1 interactive=sdl-joined}
Hai nửa của chứng minh, với năng lượng của mỗi chu trình tính bằng jun. (a) Động cơ E lấy \qty{100}{J} và sinh công \qty{25}{J}. Nó được ghép với cỗ máy C trái với Clausius, cỗ máy chuyển \qty{75}{J} của E ngược lên. Cặp máy biến \qty{25}{J} từ nguồn nóng thành công. (b) Cỗ máy K trái với Kelvin biến \qty{25}{J} thành công và chạy một tủ lạnh F chuyển \qty{75}{J} lên trên. Cặp máy chuyển \qty{75}{J} từ lạnh sang nóng mà không cần công.
:::

::: example ex:sdl-equivalence (Chứng minh bằng con số)
Động cơ E chạy giữa hai nguồn nhiệt. Mỗi chu trình, nó lấy \qty{100}{J} từ nguồn nóng, sinh công \qty{25}{J} và nhả \qty{75}{J} cho nguồn lạnh. (a) Cỗ máy C trái với Clausius chuyển \qty{75}{J} từ nguồn lạnh sang nguồn nóng mỗi chu trình. Tìm tác dụng tổng hợp của E và C. (b) Cỗ máy K trái với Kelvin biến \qty{25}{J} nhiệt lượng lấy từ nguồn nóng thành công. Công ấy chạy E theo chiều ngược, như một tủ lạnh. Tìm tác dụng tổng hợp.

*Giải.* (a) Nguồn lạnh nhận \qty{75}{J} từ E và mất \qty{75}{J} cho C, nên không thay đổi. Nguồn nóng mất \qty{100}{J} cho E và nhận \qty{75}{J} từ C, tức mất \qty{25}{J}. Cặp máy sinh công \qty{25}{J}. Nhiệt từ một nguồn đã thành công, và không có gì khác: Kelvin sai.

(b) Chạy ngược, E nhận \qty{25}{J} công và \qty{75}{J} từ nguồn lạnh, rồi nhả \qty{100}{J} cho nguồn nóng. K lấy \qty{25}{J} từ nguồn nóng. Vậy nguồn nóng nhận $100 - 25 = \qty{75}{J}$, nguồn lạnh mất \qty{75}{J}, và không còn công. Nhiệt đã đi từ lạnh sang nóng, và không có gì khác: Clausius sai.

*Kiểm tra.* Ở cả hai phần, năng lượng đều khớp, đúng như nguyên lí thứ nhất đòi hỏi. Chỉ có nguyên lí thứ hai bị vi phạm.
:::

Từ đây, ta nói về *nguyên lí thứ hai*, ở dạng nào hợp với bài toán thì dùng dạng ấy. Dạng của Kelvin hợp với động cơ, còn dạng của Clausius hợp với tủ lạnh và dòng nhiệt. Nhiệt động lực học không chứng minh dạng nào cả, vì cả hai đều dựa trên kinh nghiệm: chưa ai từng đóng được con tàu ở đầu mục, dù nhiều người đã thử.

::: check chk:sdl-statements
1. Một nhà phát minh nói rằng động cơ của mình mỗi chu trình lấy \qty{1000}{J} nhiệt từ không khí trong phòng và sinh công \qty{1000}{J}. Nó vi phạm định luật nào, và tuân theo định luật nào?
2. Khối khí trong xilanh nhận \qty{200}{J} nhiệt ở nhiệt độ không đổi và sinh công \qty{200}{J} lên pit-tông. Vì sao điều này không vi phạm phát biểu Kelvin?
3. Tủ lạnh chuyển nhiệt từ bên trong lạnh ra căn bếp ấm hơn. Vì sao nó không vi phạm phát biểu Clausius?
4. Trong @ex:sdl-equivalence a, giả sử C cần \qty{10}{J} công mỗi chu trình. Tìm tác dụng tổng hợp của cặp máy.
:::
