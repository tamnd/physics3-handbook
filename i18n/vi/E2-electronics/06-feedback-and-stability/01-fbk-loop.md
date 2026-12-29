---
title: Vòng hồi tiếp
source: content/E2-electronics/06-feedback-and-stability/01-fbk-loop.md
source_hash: "65ef05b4"
translator: agent
reviewed_by: ""
---

Người lái xe giữ xe trong làn bằng cách nhìn đường và đánh lái ngược lại mỗi khi xe trôi lệch. Cái phao trong bể nước đóng van lại khi nước dâng lên. Các bộ khuếch đại thuật toán ở Chương 5 cũng giữ hai đầu vào bằng nhau theo cách ấy. Mỗi ví dụ là một vòng: một phần của đầu ra quay về và sửa đầu vào. Mục này vẽ mọi vòng như thế bằng hai khối, viết hệ số khuếch đại của nó một lần cho tất cả, rồi tìm xem vòng mang lại gì và phải trả giá gì.

## Hai khối và một nút

::: figure fig:fbk-block {fig=e2-06-block width=0.8}
Một vòng gồm hai khối và một nút. Đầu vào $x_\mathrm{in}$ đi vào một nút, nơi tín hiệu hồi tiếp $\beta_\mathrm{f}x_\mathrm{out}$ bị trừ đi. Phần còn lại, sai lệch $e$, đi qua khối thuận có hệ số khuếch đại $A$ để tới đầu ra. Khối hồi tiếp đưa phần $\beta_\mathrm{f}$ của đầu ra quay về. Một tín hiệu đi hết một vòng thì bị nhân với $A\beta_\mathrm{f}$, tức hệ số khuếch đại vòng $L$.
:::

@fig:fbk-block vẽ một vòng bằng hai khối và một nút. Tín hiệu có thể là hiệu điện thế, như trong bộ khuếch đại thuật toán, hoặc là áp suất âm, tốc độ hay nhiệt độ. Khối thuận nhân tín hiệu vào nó với $A$. Trong bộ khuếch đại thuật toán, $A$ là hệ số khuếch đại vòng hở của Chương 5. Nói chung $A$ thay đổi theo tần số và là một số phức, giống hệ số khuếch đại của bộ lọc ở Chương 2. Khối hồi tiếp đưa phần $\beta_\mathrm{f}$ của đầu ra về nút. Nút lấy đầu vào trừ đi tín hiệu hồi tiếp, và phần còn lại là sai lệch,
$$ e = x_\mathrm{in} - \beta_\mathrm{f}x_\mathrm{out} . $$ {#eq:fbk-error}

::: derivation der:fbk-loop (Hệ số khuếch đại của một vòng) {lean="none: physics3-lean does not state the gain of a loop yet; it is asked for, with its limit 1/beta_f as the loop gain grows"}
Khối thuận cho $x_\mathrm{out} = Ae = A(x_\mathrm{in} - \beta_\mathrm{f}x_\mathrm{out})$. Gom đầu ra về vế trái: $x_\mathrm{out}(1 + A\beta_\mathrm{f}) = Ax_\mathrm{in}$. Vậy hệ số khuếch đại vòng kín là
$$ G = \frac{x_\mathrm{out}}{x_\mathrm{in}} = \frac{A}{1 + L} , \qquad L = A\beta_\mathrm{f} . $$ {#eq:fbk-loop}
Sai lệch là $e = x_\mathrm{out}/A = x_\mathrm{in}/(1 + L)$. Khi $L$ tăng, $G \to 1/\beta_\mathrm{f}$ và sai lệch tiến về không.
:::

Đây lại là @eq:opa-loop, nay áp dụng cho mọi vòng. Tích $L$ chính là cái mà Chương 5 gọi là hệ số khuếch đại đi hết cả vòng. Muốn đo nó, ta cắt vòng ở nút và đưa một tín hiệu nhỏ vào khối thuận. Tín hiệu quay về chỗ cắt sau khi bị nhân với $L$, và khi vòng đóng thì nút trừ nó khỏi đầu vào.

::: definition def:fbk-loop-gain (Hệ số khuếch đại vòng)
**Hệ số khuếch đại vòng** $L = A\beta_\mathrm{f}$ là tích các hệ số khuếch đại của các khối trong một vòng. Đó là thừa số mà một tín hiệu bị nhân lên sau một lượt đi hết vòng. Nó là một số phức và thay đổi theo tần số.
:::

Chính nút làm cho vòng tự sửa được. Giả sử đầu ra quá lớn. Khi đó phần quay về nhiều hơn, sai lệch nhỏ đi, và khối thuận hạ đầu ra xuống. Đây lại là bộ ổn nhiệt của Chương 5, và cũng là người lái xe cầm vô lăng.

::: definition def:fbk-negative (Hồi tiếp âm)
Một vòng có **hồi tiếp âm** khi tín hiệu quay về chống lại sự thay đổi đã gây ra nó. Trên @fig:fbk-block điều này đúng khi $L$ là một số dương. Sai lệch khi đó bằng đầu vào chia cho $1 + L$.
:::

Một vòng hồi tiếp âm cần một chút sai lệch để làm việc. Khối thuận tạo đầu ra từ sai lệch, nên sai lệch không bao giờ bằng không. Với $L = 1000$, sai lệch bằng một phần nghìn đầu vào. Vì thế đầu ra của một bộ khuếch đại thuật toán có hồi tiếp vẫn để lại vài micrôvôn giữa hai đầu vào, như Chương 5 đã thấy.

## Hệ số khuếch đại không phụ thuộc linh kiện

Làm sao một hệ số khuếch đại chỉ biết trong khoảng gấp đôi lại cho ra một hệ số khuếch đại biết tới một phần nghìn? @eq:fbk-loop trả lời bằng con số.

::: example ex:fbk-gain (Hệ số khuếch đại 100 từ hệ số khuếch đại 100 000)
*Bài toán.* Một khối thuận có $A = 10^5$, và khối hồi tiếp có $\beta_\mathrm{f} = 0{,}01$. Tìm hệ số khuếch đại vòng, hệ số khuếch đại vòng kín và sai lệch. Sau đó cho $A$ giảm 10 %, rồi giảm một nửa. $G$ thay đổi bao nhiêu?

*Lời giải.* Hệ số khuếch đại vòng là $L = 10^5 \times 0{,}01 = 1000$. Theo @eq:fbk-loop, $G = 10^5/1001 = 99{,}90$, thấp hơn giá trị lí tưởng $1/\beta_\mathrm{f} = 100$ là 0,1 %. Sai lệch bằng đầu vào chia cho 1001. Với $A = 90\,000$, ta có $L = 900$ và $G = 90\,000/901 = 99{,}889$. Hệ số khuếch đại giảm 0,011 %, bằng một phần nghìn sự thay đổi của $A$. Với một nửa hệ số khuếch đại thuận, $L = 500$ và $G = 50\,000/501 = 99{,}80$. $A$ thay đổi gấp đôi mà $G$ chỉ dịch 0,1 %.

*Kiểm tra.* Mức giảm 0,011 % bằng $10\,\%/1001$, đúng như @eq:fbk-desens ở dưới dự đoán cho một thay đổi nhỏ. Cái giá thì thấy ngay: ta mua hệ số khuếch đại $10^5$ mà chỉ dùng 100. Chính thừa số 1001 mà vòng bỏ đi đã giữ $G$ đứng yên.
:::

::: derivation der:fbk-desens (Hệ số khuếch đại phụ thuộc khối thuận ít đến đâu)
Lấy đạo hàm @eq:fbk-loop theo $A$: $\mathrm{d}G/\mathrm{d}A = 1/(1 + A\beta_\mathrm{f})^2$. Chia cho $G = A/(1 + A\beta_\mathrm{f})$:
$$ \frac{\mathrm{d}G}{G} = \frac{1}{1 + L}\,\frac{\mathrm{d}A}{A} . $$ {#eq:fbk-desens}
Tương tự, $\mathrm{d}G/G = -[L/(1 + L)]\,\mathrm{d}\beta_\mathrm{f}/\beta_\mathrm{f}$, gần bằng $-\mathrm{d}\beta_\mathrm{f}/\beta_\mathrm{f}$ khi $L$ lớn.
:::

Nửa sau của kết quả quan trọng không kém nửa đầu. Một thay đổi nhỏ của khối thuận đến được hệ số khuếch đại sau khi bị chia cho $1 + L$. Một thay đổi của khối hồi tiếp thì đi qua nguyên vẹn. Vậy hồi tiếp làm hệ số khuếch đại tốt bằng khối hồi tiếp, và không hơn. Hai điện trở sai số 0,1 % cho hệ số khuếch đại chính xác cỡ 0,2 %, dù các tranzito bên trong làm gì đi nữa. Một bộ ổn nhiệt có nhiệt kế đọc cao $\qty{1}{K}$ sẽ giữ phòng lạnh hơn $\qty{1}{K}$. Vì thế người thiết kế đặt các linh kiện rẻ, hay trôi vào khối thuận, còn các linh kiện ổn định và chính xác vào khối hồi tiếp. Các bộ khuếch đại đường dây điện thoại của Black làm đúng như vậy: đèn điện tử ở khối thuận, điện trở ở khối hồi tiếp [@black1934].

## Ít méo hơn

::: figure fig:fbk-crossover {fig=e2-06-crossover width=1}
(a) Một MCP6002 điều khiển một cặp tranzito, 2N3904 và 2N3906, đủ sức cấp dòng cho một loa nhỏ $\qty{8}{Ω}$. Cặp tranzito chạy bằng nguồn $\qty{5.0}{V}$, và một tụ điện $\qty{470}{\mu F}$ chặn hiệu điện thế trung bình $\qty{2.5}{V}$ không cho vào loa. Dây hồi tiếp đi từ cực phát của cặp tranzito về đầu vào đảo. (b) Một hàm sin biên độ $\qty{1.0}{V}$ tần số $\qty{1}{kHz}$ quanh $\qty{2.5}{V}$ (nét đứt). Nếu lấy hồi tiếp từ đầu ra của bộ khuếch đại thuật toán, cặp tranzito mất $\qty{0.6}{V}$ mỗi chiều và không cho ra gì ở giữa (nét mực). Khi vòng bao cả cặp tranzito, đầu ra bám theo đầu vào trong phạm vi $\qty{0.05}{V}$ (nét màu).
:::

Một bộ khuếch đại thuật toán cho tối đa vài chục miliampe, mà loa $\qty{8}{Ω}$ cần $\qty{125}{mA}$ để có biên độ $\qty{1}{V}$. Cặp tranzito trên @fig:fbk-crossover (a) cung cấp dòng điện đó. Cả hai đều là mạch lặp cực phát, làm từ các tranzito của Chương 4: cực phát đi theo cực gốc. Tranzito npn dẫn khi cực gốc cao hơn cực phát khoảng $\qty{0.6}{V}$, và đẩy dòng vào tải. Tranzito pnp dẫn khi cực gốc thấp hơn cực phát khoảng $\qty{0.6}{V}$, và kéo dòng ra. Ở giữa, không tranzito nào dẫn. Mô hình sụt áp cố định $\qty{0.6}{V}$ này còn thô, vì ở một tranzito thật, hiệu điện thế cực gốc tăng chậm theo dòng điện, nhưng nó cho thấy hiệu ứng.

Hãy cấp tín hiệu cho cặp tranzito từ một bộ khuếch đại thuật toán mắc thành bộ lặp điện áp, với hồi tiếp lấy từ chính đầu ra của nó. Đường nét mực trên @fig:fbk-crossover (b) cho thấy kết quả. Khi đi lên, đầu ra bằng đầu vào trừ $\qty{0.6}{V}$; khi đi xuống, nó bằng đầu vào cộng $\qty{0.6}{V}$. Khi đầu vào còn cách điểm giữa chưa tới $\qty{0.6}{V}$, đầu ra bằng không. Mỗi lần qua điểm giữa, đầu ra chết trong $\qty{0.2}{ms}$. *Méo giao điểm* này nghe rất chói tai. Nó tệ nhất với âm thanh nhỏ, vì chúng nằm phần lớn thời gian trong khoảng chết.

Bây giờ chuyển dây hồi tiếp về các cực phát, như vẽ trên @fig:fbk-crossover (a). Vòng giờ chứa cả cặp tranzito. Để thấy điều đó có tác dụng gì, coi chỗ cong của khối thuận như một sai số $d$ cộng vào đầu ra của nó: $x_\mathrm{out} = Ae + d$. Dùng @eq:fbk-error,
$$ x_\mathrm{out} = \frac{A}{1 + L}\,x_\mathrm{in} + \frac{d}{1 + L} . $$ {#eq:fbk-distortion}
Tín hiệu giữ nguyên hệ số khuếch đại $G$, còn sai số thêm vào bị chia cho $1 + L$. Vòng thấy sai số ở đầu ra và sửa nó, cũng như sửa sự trôi của $A$.

Ở $\qty{1}{kHz}$, MCP6002 có $A = f_\mathrm{GBW}/f = 1000$, vì hệ số khuếch đại của nó giảm theo $1/f$ trên $\qty{2.5}{Hz}$ (@eq:opa-bandwidth), và bộ lặp có $\beta_\mathrm{f} = 1$. Vậy $L = 1000$, và một chỗ cong nhỏ sẽ bị thu nhỏ một nghìn lần. Nhưng vùng chết không phải chỗ cong nhỏ. Trong vùng đó cặp tranzito không cho gì đi qua, nên hệ số khuếch đại thuận, và cả hệ số khuếch đại vòng, đều bằng không. Bộ khuếch đại thuật toán phải đẩy đầu ra nhảy qua khoảng trống $\qty{1.2}{V}$, nhờ sai lệch thúc đẩy, và việc đó tốn thời gian. Với tốc độ biến thiên $\qty{0.6}{V/\mu s}$, cú nhảy cần ít nhất $\qty{2}{\mu s}$. Đường nét màu trên @fig:fbk-crossover (b) cho thấy phần còn lại. Đầu ra bám đầu vào trong phạm vi $\qty{0.05}{V}$. Sai số vượt $\qty{2}{mV}$ chỉ trong khoảng $\qty{8}{\mu s}$ ở mỗi lần qua điểm giữa, so với $\qty{0.2}{ms}$ đầu ra chết khi không có vòng.

## Dải thông rộng hơn

Chương 5 đã gặp món quà thứ ba. Tự nó, MCP6002 có tần số gãy ở $\qty{2.5}{Hz}$. Với $\beta_\mathrm{f} = 0{,}01$, vòng kín phẳng tới $\qty{10}{kHz}$, theo @eq:opa-bandwidth. Nói theo ngôn ngữ của vòng, $G$ ở gần $1/\beta_\mathrm{f}$ chừng nào $\lvert L\rvert$ còn lớn hơn 1 nhiều. Dải thông kết thúc ở chỗ $\lvert L\rvert$ đã giảm còn khoảng 1. Ở tần số thấp $L = 398\,000 \times 0{,}01 = 3980$, và tần số gãy dời lên theo thừa số $1 + L = 3981$, từ $\qty{2.51}{Hz}$ tới $\qty{10.0}{kHz}$. Hệ số khuếch đại giảm cùng thừa số đó. Hồi tiếp đổi hệ số khuếch đại lấy dải thông, và tích của hai đại lượng vẫn giữ ở $\qty{1}{MHz}$.

## Hồi tiếp phải trả giá gì

Vòng phải trả gì cho tất cả những điều ấy? Hồi tiếp có ba cái giá. Cái giá thứ nhất là hệ số khuếch đại: vòng bỏ đi thừa số $1 + L$, nên khối thuận phải có hệ số khuếch đại lớn hơn nhiều so với phần được dùng. Thứ hai, vòng không sửa được chính cái nó dùng để đo. Sai số của khối hồi tiếp, hay nhiễu đi vào cùng đầu vào, đi qua như thể không có vòng. Cái giá thứ ba là thời gian. Tín hiệu cần thời gian để đi hết vòng, và khối thuận làm dịch pha của nó, ở tần số cao càng nhiều. Nếu tín hiệu quay về đủ muộn, nó cộng thêm vào đầu vào thay vì chống lại. Khi đó hồi tiếp âm đã thành hồi tiếp dương, và mục sau sẽ hỏi điều đó xảy ra khi nào.

::: check chk:fbk-loop
1. Một vòng có $A = 2 \times 10^4$ và $\beta_\mathrm{f} = 0{,}02$. Tìm $L$, $G$ và sai lệch tính theo phần của đầu vào.
2. Hệ số khuếch đại thuận ở câu 1 giảm 1 %. $G$ thay đổi theo tỉ lệ bao nhiêu?
3. Trong cùng vòng ấy, hệ số hồi tiếp tăng 1 %. $G$ thay đổi thế nào?
4. Khi không có hồi tiếp, một tầng cho đầu ra $\qty{2.0}{V}$ kèm $\qty{0.2}{V}$ méo. Người ta khép quanh nó một vòng có $L = 99$, và tăng đầu vào để đầu ra lại là $\qty{2.0}{V}$. Méo bây giờ lớn bao nhiêu?
:::
