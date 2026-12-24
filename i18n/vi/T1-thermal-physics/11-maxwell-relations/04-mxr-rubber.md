---
title: "Dây cao su"
source: content/T1-thermal-physics/11-maxwell-relations/04-mxr-rubber.md
source_hash: "52fcd072"
translator: agent
reviewed_by: ""
---

Vì sao một dây cao su bị kéo giãn lại ấm lên khi chẳng có gì cọ xát nó? Dây cao su là một hệ nhiệt động như chất khí, chỉ có chiều dài thay cho thể tích. Các hệ thức của @sec:mxr-relations dùng được cho nó, và chúng biến hơi ấm ấy thành một điều về lực căng của dây.

## Dây cao su như một hệ nhiệt động

Cho dây dài $L$ kéo với lực căng $f$. Để kéo dây dài thêm $\mathrm{d}L$, tay thực hiện lên nó công $f\,\mathrm{d}L$. Chất khí nhận công $-p\,\mathrm{d}V$, có dấu trừ, vì khí đẩy ra ngoài còn dây kéo vào trong. Cao su giữ nguyên thể tích khi bị kéo, nên công của không khí lên nó nhỏ và ta bỏ qua. Phương trình cơ bản @eq:ent-fundamental trở thành
$$ \mathrm{d}U = T\,\mathrm{d}S + f\,\mathrm{d}L . $$ {#eq:mxr-band-du}
Năng lượng Helmholtz $F = U - TS$ của @eq:fre-helmholtz khi đó biến thiên một lượng
$$ \mathrm{d}F = -S\,\mathrm{d}T + f\,\mathrm{d}L , $$ {#eq:mxr-band-df}
tức là @eq:fre-df với $f$ thay cho $-p$ và $L$ thay cho $V$. Các đạo hàm hỗn hợp cấp hai của $F$ bằng nhau, như trong @der:mxr-maxwell, nên
$$ \left(\frac{\partial S}{\partial L}\right)_T = -\left(\frac{\partial f}{\partial T}\right)_L . $$ {#eq:mxr-band-maxwell}
Vế phải là một phép đo trên bàn thí nghiệm: giữ dây ở chiều dài không đổi, làm ấm nó và đọc lực căng. Vế trái là entropy mà dây nhận thêm khi bị kéo ở nhiệt độ không đổi, và không dụng cụ nào chỉ ra nó.

Chia @eq:mxr-band-du cho $\mathrm{d}L$ ở nhiệt độ không đổi, rồi thay độ dốc của entropy bằng @eq:mxr-band-maxwell:
$$ f = \left(\frac{\partial U}{\partial L}\right)_T + T\left(\frac{\partial f}{\partial T}\right)_L . $$ {#eq:mxr-band-f}
Đây là phương trình năng lượng @eq:mxr-energy của dây. Lực căng có hai phần. Phần thứ nhất đến từ năng lượng, như khi các liên kết giữa những nguyên tử của lò xo thép bị kéo giãn. Phần thứ hai đến từ entropy.

## Lực căng tăng theo nhiệt độ

Giữ một dây cao su tự nhiên ở chiều dài không đổi, đã kéo dài hơn khoảng \qty{10}{\%}, rồi làm ấm nó. Lực căng tăng tỉ lệ với nhiệt độ tuyệt đối, như Meyer và Ferri tìm ra năm 1935 [@meyer1935; @anthony1942]. @fig:mxr-band-tension vẽ định luật này cho ba độ giãn. Kéo dài mỗi đường xuống dưới thì nó đi qua gần gốc tọa độ.

::: figure fig:mxr-band-tension {fig=t1-11-band-tension width=0.8}
Lực căng trên mỗi mét vuông tiết diện lúc chưa kéo, theo nhiệt độ, cho dây được giữ ở 1,5; 2 và 3 lần chiều dài ban đầu. Mô hình của @eq:mxr-band-law với $\mu = \qty{0.40}{MPa}$ ở \qty{295}{K}. Các đường liền phủ khoảng nhiệt độ của căn phòng và máy sấy tóc, các đường đứt kéo dài chúng tới \qty{0}{K}.
:::

Nếu $f$ tỉ lệ với $T$ ở $L$ không đổi, thì $T(\partial f/\partial T)_L = f$. Theo @eq:mxr-band-f, phần năng lượng khi đó bằng không, $(\partial U/\partial L)_T = 0$. Toàn bộ lực kéo của dây đến từ entropy. Đó là **tính đàn hồi entropy**. Hệ thức Maxwell khi đó cho
$$ \left(\frac{\partial S}{\partial L}\right)_T = -\frac{f}{T} < 0 . $$
Kéo giãn dây làm entropy của nó giảm. Nếu giữ ở nhiệt độ không đổi, dây bị kéo phải nhả entropy ra không khí dưới dạng nhiệt. Lò xo thép thì ngược lại. Lực kéo của nó đến từ năng lượng của các liên kết, năng lượng này tăng khi chúng bị kéo giãn.

## Vì sao entropy giảm

Cao su gồm những chuỗi phân tử dài, nối ngang với nhau ở vài điểm thành một mạng lưới. Mỗi chuỗi có thể gập ở từng liên kết trong hàng nghìn liên kết của nó. Bị chuyển động nhiệt lắc liên tục, chuỗi có thể mang bất kì hình dạng nào trong vô số hình dạng. Khi hai đầu chuỗi ở gần nhau, chuỗi có nhiều hình dạng hơn hẳn so với khi hai đầu ở xa. @fig:mxr-chain cho thấy điều này với một chuỗi đồ chơi gồm 20 mắt xích.

::: figure fig:mxr-chain {fig=t1-11-chain width=1 interactive=mxr-chain}
Một chuỗi đồ chơi gồm 20 mắt xích, mỗi mắt xích chỉ sang phải hoặc sang trái. Các mắt xích được vẽ hơi tách nhau để thấy rõ từng cái. (a) Một hình dạng cuộn lại với 10 mắt xích mỗi chiều, nên hai đầu trùng nhau. (b) Một hình dạng kéo giãn với 16 mắt xích sang phải. (c) Số hình dạng $\Omega$ có $n$ mắt xích sang phải. Nó giảm từ 184756 tại $n = 10$ xuống 1 tại $n = 20$.
:::

::: derivation der:mxr-chain (Lực căng của một chuỗi)
Lấy một chuỗi gồm $N$ mắt xích dài $b$, mỗi mắt xích chỉ theo $+x$ hoặc $-x$. Với $n$ mắt xích theo $+x$, hai đầu cách nhau
$$ L = nb - (N - n)b = (2n - N)b . $$
Số cách chọn $n$ mắt xích chỉ theo $+x$ là
$$ \Omega(n) = \frac{N!}{n!\,(N - n)!} . $$
Đặt $n = N/2 + m$, để $L = 2mb$. Đi từ $n - 1$ tới $n$ thì $\Omega$ được nhân với $(N - n + 1)/n$. Với $n = N/2 + j$, thừa số ấy là
$$ \frac{N/2 - j + 1}{N/2 + j} \approx 1 - \frac{2j - 1}{N/2} , $$
khi $j$ nhỏ hơn nhiều so với $N$. Với $\ln(1 - u) \approx -u$ khi $u$ nhỏ, lôgarit của thừa số là $-2(2j - 1)/N$. Cộng các bước từ $j = 1$ tới $j = m$. Tổng các số lẻ $1 + 3 + \dots + (2m - 1)$ bằng $m^2$, nên
$$ \ln \Omega = \ln \Omega_0 - \frac{2m^2}{N} = \ln \Omega_0 - \frac{L^2}{2Nb^2} , $$
trong đó $\Omega_0$ là số hình dạng khi $L = 0$. Chương 14 chứng tỏ entropy là $S = k_\mathrm{B} \ln \Omega$, với $k_\mathrm{B}$ là hằng số Boltzmann, và ở đây ta mượn trước kết quả ấy:
$$ S = S_0 - \frac{k_\mathrm{B} L^2}{2Nb^2} . $$
Các mắt xích quay tự do, nên năng lượng không phụ thuộc vào $L$. Theo @eq:mxr-band-df, $f = (\partial F/\partial L)_T$, và với $F = U - TS$,
$$ f = -T\left(\frac{\partial S}{\partial L}\right)_T = \frac{k_\mathrm{B} T L}{N b^2} . $$ {#eq:mxr-chain-f}
:::

::: lean der:mxr-chain
Lean kiểm tra bốn bước của phép suy ra này: chiều dài của chuỗi, thừa số $(N - n + 1)/n$ khi thêm một mắt xích, tổng các bước nhỏ, và độ dốc của $S(L)$. Công thức $S = k_\mathrm{B}\ln\Omega$ và dạng gần đúng của lôgarit cho chuỗi dài không được chứng minh trong Lean.
:::

Chuỗi kéo như một lò xo, tỉ lệ với độ giãn, nhưng độ cứng của nó tăng theo nhiệt độ. Kiểm tra hệ thức Maxwell @eq:mxr-band-maxwell: độ dốc của entropy là $-k_\mathrm{B}L/(Nb^2)$, và $-(\partial f/\partial T)_L$ cũng bằng chừng ấy. Phép gần đúng vẫn tốt ngay cả với chuỗi ngắn. Với $N = 20$ và $n = 15$, phép đếm chính xác cho $\ln(15504/184756) = -2{,}48$, so với $-2m^2/N = -2{,}50$.

Chuỗi kéo không phải vì các mắt xích hút nhau. Nó kéo vì chuyển động nhiệt lắc nó, và một chuỗi bị lắc thì dễ ở dạng cuộn hơn nhiều so với dạng thẳng. Chuỗi nóng hơn bị lắc mạnh hơn, nên kéo mạnh hơn. Về bản chất, chất khí của @sec:ent-changes cũng vậy. Nó đẩy vì các phân tử có nhiều chỗ hơn trong thể tích lớn hơn, và ở thể tích không đổi áp suất của nó tăng theo $T$.

## Kéo nhanh thì nóng lên

Kéo nhanh thì nhiệt không kịp truyền đi, nên entropy của dây giữ nguyên. Gọi $C_L = T(\partial S/\partial T)_L$ là nhiệt dung của dây ở chiều dài không đổi. Quy tắc vòng @eq:mxr-cyclic cho
$$ \left(\frac{\partial T}{\partial L}\right)_S = -\frac{(\partial S/\partial L)_T}{(\partial S/\partial T)_L} = \frac{T}{C_L}\left(\frac{\partial f}{\partial T}\right)_L . $$
Với dây có lực căng tăng theo $T$, độ dốc này là $f/C_L$, nên $C_L\,\mathrm{d}T = f\,\mathrm{d}L$. Toàn bộ công của tay đi vào việc làm ấm dây. Nó chẳng còn chỗ nào khác để đi, vì năng lượng không phụ thuộc vào chiều dài.

Dây thật giãn được rất dài, và lực căng không tỉ lệ với $L$. Một mạng chuỗi giữ nguyên thể tích cho định luật
$$ f = \mu A_0 \left(\lambda - \frac{1}{\lambda^2}\right) , \qquad \lambda = \frac{L}{L_0} , $$ {#eq:mxr-band-law}
trong đó $L_0$ và $A_0$ là chiều dài và tiết diện của dây lúc chưa kéo. Môđun trượt $\mu$ tăng tỉ lệ với $T$, và cao su của Treloar có $\mu$ gần \qty{0.4}{MPa} [@treloar1944]. Công kéo dây từ $L_0$ tới $\lambda L_0$ là $\int f\,\mathrm{d}L$ với $\mathrm{d}L = L_0\,\mathrm{d}\lambda$. Tính cho mỗi đơn vị thể tích $V_0 = A_0 L_0$, công ấy là
$$ \frac{W}{V_0} = \mu \int_1^\lambda \left(\lambda' - \frac{1}{\lambda'^2}\right) \mathrm{d}\lambda' = \mu\left(\frac{\lambda^2}{2} + \frac{1}{\lambda} - \frac{3}{2}\right) . $$ {#eq:mxr-band-work}

::: example ex:mxr-band-twice (Dây kéo dài gấp đôi)
Một dây cao su tự nhiên ở \qty{295}{K} bị kéo nhanh tới gấp đôi chiều dài. Lấy $\mu = \qty{0.40}{MPa}$, khối lượng riêng \qty{920}{kg/m^3} và nhiệt dung riêng \qty{1880}{J/(kg.K)} ở \qty{298}{K} [@bekkedahl1935]. Tìm độ tăng nhiệt độ của dây. Làm lại với bốn lần chiều dài.

*Giải.* Theo @eq:mxr-band-work với $\lambda = 2$,
$$ \frac{W}{V_0} = 0.40 \times 10^6 \times \left(2 + 0.5 - 1.5\right) = \qty{0.40e6}{J/m^3} . $$
Mỗi mét khối cao su có nhiệt dung $\rho c = 920 \times 1880 = \qty{1.73e6}{J/(m^3 K)}$. Toàn bộ công làm ấm dây, nên
$$ \Delta T = \frac{0.40 \times 10^6}{1.73 \times 10^6} = \qty{0.23}{K} . $$
Với $\lambda = 4$, biểu thức trong ngoặc là $8 + 0{,}25 - 1{,}5 = 6{,}75$, nên $W/V_0 = \qty{2.70e6}{J/m^3}$ và $\Delta T = \qty{1.56}{K}$.

*Kiểm tra.* Môi cảm nhận được thay đổi cỡ một kelvin, nên dây kéo gấp đôi chỉ hơi âm ấm, còn dây kéo gấp bốn thì thấy rõ là ấm. Điều đó khớp với thí nghiệm mở đầu của @fig:mxr-opening.
:::

@fig:mxr-band-warming vẽ độ tăng nhiệt độ theo độ giãn. Lúc đầu nó tăng chậm, rồi tăng vọt, theo bình phương của $\lambda$. Quá khoảng bốn lần chiều dài, cao su tự nhiên bắt đầu kết tinh, và nhiệt tỏa ra khi kết tinh làm dây ấm hơn cả mô hình. Khi thả ra, dây làm điều ngược lại: entropy giữ nguyên, lực căng sinh công lên tay, và dây lạnh đi đúng chừng ấy.

::: figure fig:mxr-band-warming {fig=t1-11-band-warming width=0.8 interactive=mxr-band}
Độ tăng nhiệt độ của dây cao su tự nhiên bị kéo nhanh từ chiều dài tự nhiên tới $\lambda$ lần chiều dài ấy, theo @eq:mxr-band-work với $\mu = \qty{0.40}{MPa}$ và $\rho c = \qty{1.73e6}{J/(m^3 K)}$. Mô hình. Các chấm đánh dấu \qty{0.23}{K} tại $\lambda = 2$ và \qty{1.56}{K} tại $\lambda = 4$.
:::

## Dây ngắn lại khi bị nung nóng

Giờ là lời đáp cho câu hỏi Dự đoán. Chai nước kéo với một lực không đổi. Nếu dây được làm ấm, $\mu$ tăng theo $T$, nên dây chỉ cần $\lambda - \lambda^{-2}$ nhỏ hơn để kéo cùng một lực. Dây ngắn lại, và chai nước được nâng lên. John Gough tìm ra điều này năm 1805, với một dải cao su và một quả nặng [@gough1805]. Ông cũng cảm thấy hơi ấm của cú kéo nhanh trên môi, như ở phần mở đầu. Năm 1859, Joule đo cẩn thận cả hai hiệu ứng [@joule1859].

Dây thép thì ngược lại. Giữ ở chiều dài không đổi và làm ấm, nó muốn nở ra, nên lực căng giảm. Theo @eq:mxr-band-maxwell, entropy của nó khi đó tăng lúc bị kéo, và kéo nhanh làm nó lạnh đi. Bản thân cao su có cả hai cách. Khi giãn chưa tới khoảng \qty{10}{\%}, nó cư xử như dây thép, vì sự nở nhiệt thông thường thắng lực kéo của các chuỗi [@anthony1942].

::: check chk:mxr-rubber
1. Một dây được giữ ở chiều dài không đổi kéo với lực \qty{2.00}{N} ở \qty{290}{K}. Lực căng tỉ lệ với $T$. Tìm lực căng ở \qty{320}{K}.
2. Với dây của câu 1 ở \qty{290}{K}, tìm $(\partial S/\partial L)_T$.
3. Dùng @eq:mxr-band-work để tìm công trên mỗi mét khối cần để kéo dây tới 1,5 lần chiều dài, với $\mu = \qty{0.40}{MPa}$.
4. Vì sao dây phải nhả nhiệt ra không khí khi bị kéo chậm ở nhiệt độ không đổi?
:::
