---
title: Đọc hàm sóng từ thế năng
source: content/Q2-quantum-mechanics/02-stationary-states/05-sst-shape.md
source_hash: "d6dc8966"
translator: agent
reviewed_by: ""
---

Ít có giếng nào giải được bằng một công thức. Nhưng hàm sóng nào cũng theo một vài quy tắc về hình dạng, và nhờ chúng bạn có thể phác hoạ nó trước khi máy tính vẽ ra. Bản phác hoạ còn giúp bạn tránh sai sót: nếu máy tính cho một hình khác, thì một trong hai bên đã sai, và bạn sẽ muốn biết là bên nào.

## Nó cong về phía nào?

Viết @eq:sst-tise với đạo hàm bậc hai ở một vế:
$$ \frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} = -\frac{2m}{\hbar^2}\,\bigl(E - U(x)\bigr)\,\psi . $$ {#eq:sst-curvature}
Đạo hàm bậc hai cho biết đường cong uốn thế nào. Vậy dấu của $E - U$ quyết định hình dạng tại mỗi chỗ, như @fig:sst-curvature cho thấy.

- Nơi $E > U$, $\psi''$ trái dấu với $\psi$. Ở phía trên trục, đường cong uốn xuống, ở phía dưới trục, nó uốn lên. Nó luôn uốn trở về phía trục. Như thế tạo thành sóng.
- Nơi $E < U$, $\psi''$ cùng dấu với $\psi$. Đường cong uốn ra xa trục. Như thế tạo thành các đuôi, và cũng tạo thành những đường chạy ra vô hạn.
- Nơi $E = U$, đường cong thẳng trong chốc lát. Một quả bóng có năng lượng $E$ sẽ quay lại ở đó, nên chỗ này gọi là điểm quay lui.

Độ uốn mạnh lên theo $|E - U|$ và theo chính $|\psi|$. Gần trục, đường cong nào cũng gần như thẳng.

::: figure fig:sst-curvature {fig=q2-02-curvature width=0.8}
Một trạng thái liên kết và thế năng của nó. Giữa hai điểm quay lui (các đường đứt nét), năng lượng cao hơn thế năng, và đường cong uốn về phía trục. Ra ngoài, nó uốn ra xa trục và tạo thành hai cái đuôi.
:::

## Bước sóng và độ cao

Trong một giếng rộng, sóng lên xuống nhiều lần, và bạn có thể nói đến bước sóng tại từng chỗ. Động năng tại chỗ $x$ là $E - U(x)$, nên theo hệ thức de Broglie,
$$ \lambda(x) = \frac{h}{\sqrt{2m\,\bigl(E - U(x)\bigr)}} . $$ {#eq:sst-local-wavelength}
Nơi giếng sâu, hạt chạy nhanh, và sóng ngắn. Nơi đáy giếng nâng lên, sóng dài ra.

Còn độ cao của sóng? Một trạng thái liên kết là tổng của một sóng đi sang phải và một sóng bằng như thế đi sang trái (@sec:sst-one-energy). Sóng đi sang phải mang một dòng xác suất, bằng mật độ của nó nhân với tốc độ $v$ (@sec:wfn-current). Trong một trạng thái dừng, không có gì dồn lại, nên dòng này như nhau ở mọi chỗ. Vậy mật độ phải lớn ở nơi tốc độ nhỏ:
$$ |\psi|^2 \propto \frac{1}{v(x)} , \qquad v(x) = \sqrt{\frac{2\,\bigl(E - U(x)\bigr)}{m}} . $$ {#eq:sst-slow}
Ở đây $|\psi|^2$ là mật độ lấy trung bình trên một bước sóng. Quả bóng cũng vậy. Nó ở lâu hơn tại nơi nó chạy chậm, nên một bức ảnh chụp vào lúc bất kì hay bắt gặp nó ở đó hơn.

::: example ex:sst-ramp (Hộp có đáy dốc)
Trong một hộp $\qty{2.0}{nm}$, đáy nâng lên đều từ 0 ở vách trái đến $\qty{6.0}{eV}$ ở vách phải. Một electron ở trạng thái số 8, với năng lượng $E = \qty{9.14}{eV}$. Hãy so sánh các sóng ở hai vách.

Ở vách trái, động năng là $K_1 = \qty{9.14}{eV}$, ở vách phải là $K_2 = \qty{3.14}{eV}$. Theo @eq:sst-local-wavelength, tỉ số của hai bước sóng là
$$ \frac{\lambda_2}{\lambda_1} = \sqrt{\frac{K_1}{K_2}} = 1.71 . $$
Theo @eq:sst-slow, mật độ ở bên phải cũng bằng 1,71 lần mật độ ở bên trái. Biên độ là căn bậc hai của nó, lớn hơn 1,31 lần. @fig:sst-ramp vẽ trạng thái đã tính. Bướu cuối cùng của nó cao bằng 1,25 lần bướu đầu tiên. Hai bướu này nằm cách vách một chút, và với đúng vị trí của chúng, quy tắc cũng cho 1,25.
:::

::: figure fig:sst-ramp {fig=q2-02-ramp width=0.8}
Trạng thái số 8 của một electron trong hộp có đáy dốc. Về bên phải, electron chậm hơn: sóng dài hơn và cao hơn. Các đường đứt nét là độ cao mà @eq:sst-slow dự đoán.
:::

Vậy câu trả lời cho câu hỏi cuối cùng ở đầu chương là: nhiều khả năng hơn ở nơi nó chạy chậm. Nhưng hãy chú ý đến điều kiện. Lập luận này cần một thế năng thay đổi ít trong phạm vi một bước sóng. Các trạng thái cao, có nhiều sóng, theo đúng quy tắc ấy. Trạng thái thấp nhất của một giếng chỉ có nửa bước sóng, và với nó quy tắc có thể sai hoàn toàn. Một quả bóng gắn vào lò xo chạy nhanh nhất ở giữa, và người ta hay gặp nó nhất ở gần hai đầu. Còn trạng thái thấp nhất của một electron trong cùng thế năng ấy thì có nhiều khả năng nhất ở giữa.

## Vì sao chỉ một số năng lượng vừa khớp

Vì sao một giếng chỉ cho phép một số năng lượng nhất định? Bạn có thể tận mắt thấy điều đó. Chọn một năng lượng $E$, bắt đầu từ xa bên trái, trong vùng cấm, với một cái đuôi nhỏ, rồi đi theo @eq:sst-curvature từng bước sang phải. Cách làm này gọi là phương pháp bắn.

@fig:sst-shooting vẽ ba lần bắn. Khi năng lượng thấp hơn một chút, đường cong uốn quá yếu trong giếng. Nó ra khỏi giếng ở bên phải khi còn quá cao và quá phẳng, uốn ra xa trục, rồi chạy lên vô hạn. Khi năng lượng cao hơn một chút, nó uốn quá mạnh, cắt trục, rồi chạy xuống vô hạn. Chỉ ở giữa hai trường hợp ấy mới có một năng lượng mà đường cong hạ xuống trục rồi ở lại đó. Năng lượng ấy là một mức.

::: figure fig:sst-shooting {fig=q2-02-shooting width=1}
Ba lần bắn vào giếng của @ex:sst-well, từ trái sang phải. (a) Năng lượng $\qty{0.92}{eV}$ quá thấp, và đường cong chạy lên. (b) Ở mức $\qty{0.961}{eV}$, nó kết thúc bằng một cái đuôi. (c) Năng lượng $\qty{1.00}{eV}$ quá cao, và đường cong chạy xuống.
:::

Bây giờ hãy tăng năng lượng thêm nữa. Đường cong uốn càng lúc càng nhanh, và các giao điểm của nó với trục dịch sang trái. Mỗi khi có thêm một giao điểm từ xa bên phải đi vào, đường cong lại một lần nữa hạ xuống đúng trục, và ta có một mức mới. Vậy các mức xếp thứ tự theo số nút:

- trạng thái thấp nhất không có nút nào bên trong giếng;
- trạng thái tiếp theo có một nút, trạng thái thứ ba có hai nút;
- trạng thái số $n$ có $n - 1$ nút.

Hai đầu ở các vách cứng không tính. Điều này đúng cho các trạng thái liên kết của mọi thế năng một chiều (math3:N4). Đó là một phép kiểm tra mạnh. Nếu máy tính cho bạn một "trạng thái kích thích thứ nhất" có hai nút, thì nó đã bỏ sót một mức.

## Gương

Nhiều giếng trông vẫn như cũ khi soi gương: $U(-x) = U(x)$, với $x = 0$ ở giữa. Điều này nói gì về các trạng thái?

::: derivation der:sst-parity (Chẵn hoặc lẻ, không còn khả năng nào khác)
Trước hết, không có hai trạng thái liên kết khác nhau nào có cùng năng lượng. Lấy hai nghiệm $\psi$ và $\phi$ ứng với một năng lượng $E$. Đạo hàm của $\psi\phi' - \psi'\phi$ là $\psi\phi'' - \psi''\phi$. Theo @eq:sst-curvature, nó bằng không, vì hai đạo hàm bậc hai có cùng một thừa số. Vậy $\psi\phi' - \psi'\phi$ là hằng số. Ở xa ngoài giếng, cả hai hàm tiến đến không, nên hằng số ấy bằng không. Khi đó $\phi'/\phi = \psi'/\psi$, và $\phi$ là một số nhân với $\psi$. Hai hàm ấy là cùng một trạng thái.

Bây giờ lấy một trạng thái liên kết $\psi(x)$ trong một giếng có gương ở $x = 0$. Ảnh gương $\psi(-x)$ của nó thoả mãn cùng phương trình, với cùng năng lượng. Theo bước thứ nhất, nó là một số nhân với chính trạng thái ấy, $\psi(-x) = c\,\psi(x)$. Soi gương hai lần thì phải trở về như cũ: $c^2 = 1$. Vậy $c$ bằng $1$ hoặc $-1$.
:::

Mỗi trạng thái liên kết của một giếng như vậy hoặc chẵn, $\psi(-x) = \psi(x)$, hoặc lẻ, $\psi(-x) = -\psi(x)$. Tính chất này của một trạng thái gọi là **tính chẵn lẻ** của nó. M2 đã tìm ra điều tương tự cho các mode của một dãy vật (@sec:chn-symmetry). Trạng thái lẻ có một nút tại $x = 0$, còn trạng thái chẵn thì không có nút ở đó. Kết hợp với quy tắc về số nút, các trạng thái phải luân phiên: chẵn, lẻ, chẵn, lẻ, bắt đầu bằng chẵn.

Tính chẵn lẻ làm bạn đỡ tốn công. Với một giếng có gương, bạn chỉ cần giải nửa bên phải. Tại điểm giữa, độ dốc bằng không với các trạng thái chẵn, và giá trị bằng không với các trạng thái lẻ. Nó còn cho bạn vài tích phân mà không phải tính. Trong một trạng thái có tính chẵn lẻ, mật độ $|\psi|^2$ là hàm chẵn, nên vị trí trung bình là điểm giữa.

Chồng chất của một trạng thái chẵn và một trạng thái lẻ thì không có tính chẵn lẻ, và mật độ của nó có thể lệch về một bên. Trạng thái của @fig:sst-slosh làm đúng như thế.

## Các bước để phác hoạ

Để phác hoạ trạng thái số $n$ trong một thế năng $U(x)$:

1. Vẽ $U(x)$ và một đường nằm ngang ở năng lượng $E$ mà bạn đoán. Đánh dấu các điểm quay lui.
2. Giữa các điểm quay lui, đặt $n - 1$ nút. Đặt chúng sát nhau hơn ở nơi $E - U$ lớn hơn.
3. Vẽ các bướu cao hơn ở nơi $E - U$ nhỏ hơn.
4. Ra ngoài, thêm các đuôi không bao giờ cắt trục. Vẽ đuôi ngắn ở nơi $U - E$ lớn. Tại một vách cứng, đường cong kết thúc ở không với một góc nhọn.
5. Nếu giếng có gương, hãy kiểm tra tính chẵn lẻ: chẵn khi $n$ lẻ, lẻ khi $n$ chẵn.

@fig:sst-gallery cho kết quả với bốn giếng. Hãy lấy tay che các đường cong, tự phác hoạ chúng, rồi so sánh.

::: figure fig:sst-gallery {fig=q2-02-gallery width=1}
Ba trạng thái thấp nhất của bốn giếng, đã tính. Mỗi trạng thái được vẽ với đường số không đặt ở độ cao bằng năng lượng của nó. (a) Hai vách cứng. (b) Thế năng của một lò xo. (c) Giếng có một bậc ở đáy. (d) Một vách cứng bên trái và một dốc thẳng bên phải, như của quả bóng ở trên sàn.
:::

::: check chk:sst-shape
1. Một trạng thái liên kết có bốn nút. Nó mang số mấy, tính từ trạng thái thấp nhất? Nếu giếng có gương, nó chẵn hay lẻ?
2. Tại một chỗ, $U$ lớn hơn $E$, và $\psi$ âm. Ở đó đường cong uốn lên hay uốn xuống?
3. Trong @fig:sst-gallery (c), trạng thái thấp nhất có bướu ở bên nào của giếng, và vì sao?
:::
