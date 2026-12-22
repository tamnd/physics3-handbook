---
title: Lực căng, dây và ròng rọc
source: content/M1-mechanics/04-everyday-forces/05-tension.md
source_hash: "c2d736ca"
translator: agent:m1ch04
reviewed_by: ""
---

Một thủy thủ có thể dùng một tay giữ được cả con thuyền trước gió, nếu sợi dây đã quấn vài vòng quanh một cái cọc trên bến. Dây thừng, dây cáp và xích truyền lực từ chỗ này sang chỗ khác, kể cả qua chỗ ngoặt, và chúng chỉ có thể kéo. Mục này định nghĩa lực căng của dây, xem ròng rọc làm gì với lực căng, và tìm hiểu vì sao chỉ vài vòng dây quanh cọc là đủ.

## Dây lí tưởng

Hãy tưởng tượng cắt sợi dây tại một điểm. Tại đó hai phần dây kéo nhau bằng hai lực bằng nhau và ngược chiều, như định luật 3 Newton nói. **Lực căng** $F_T$ của dây tại điểm đó là độ lớn của lực kéo này. Nó là một lực, đo bằng niutơn. Dây chỉ có thể kéo, nên lực căng không bao giờ âm. Dây bị chùng có lực căng bằng không.

@fig:ideal-rope vẽ một đoạn dây ngắn khối lượng $\Delta m$, bị phần dây ở mỗi bên kéo. Định luật 2 Newton theo phương của dây cho $F_{T,2} - F_{T,1} = \Delta m\,a$. Hai lực căng chỉ khác nhau một lượng bằng lực cần để làm đoạn dây đó có gia tốc. Dây lí tưởng không có khối lượng, nên với nó $F_{T,2} = F_{T,1}$.

::: figure fig:ideal-rope {fig=m1-04-ideal-rope width=0.9}
(a) Một đoạn dây ngắn với các lực kéo $F_{T,1}$ và $F_{T,2}$ của dây ở hai bên. Với dây không có khối lượng, hai lực kéo này bằng nhau. (b) Một sợi dây nặng treo vào móc: lực căng tăng từ không ở đầu tự do đến toàn bộ trọng lượng của dây ở đầu trên.
:::

::: model mod:ideal-rope (Dây lí tưởng) {lean="none: a model; a rope with mass is treated in the text"}
[Dây lí tưởng]{.idx key="dây lí tưởng"} không có khối lượng, không giãn và uốn cong tự do. Nó kéo dọc theo chính nó, và lực căng tại mọi điểm trên dây đều như nhau, kể cả khi dây có gia tốc.
:::

Dây thật gần với mô hình này khi khối lượng của dây nhỏ so với khối lượng các vật mà nó kéo. Dây có khối lượng thì lực căng thay đổi dọc theo dây. Một sợi dây treo vào móc, như trong @fig:ideal-rope, tại mỗi điểm phải mang trọng lượng của phần dây bên dưới điểm đó. Lực căng của nó tăng từ không ở đầu tự do đến toàn bộ trọng lượng của dây ở đầu trên. Một sợi cáp dài của thang máy hay của hầm mỏ phải mang cả trọng lượng của chính nó lẫn tải, và điều này giới hạn chiều dài của một sợi cáp thép.

## Ròng rọc

[Ròng rọc lí tưởng]{.idx key="ròng rọc lí tưởng"} không có khối lượng và quay không ma sát. Nó đổi hướng của dây và giữ nguyên lực căng. (Muốn chứng minh cần đến chuyển động quay của bánh xe, ở Chương 8. Một ròng rọc có khối lượng cần lực căng ở hai bên khác nhau để quay nhanh dần.) Chương 3 dùng một ròng rọc trong máy Atwood. Ở đây ta dùng ròng rọc để nâng một vật nặng bằng một lực nhỏ, như trong @fig:pulley-systems.

::: figure fig:pulley-systems {fig=m1-04-pulley-systems width=1.0}
Ba cách nâng đều một vật có trọng lượng $W$ bằng một dây lí tưởng. (a) Một ròng rọc cố định: lực kéo bằng $W$, chỉ có hướng của nó thay đổi. (b) Một ròng rọc chuyển động cùng vật: hai đoạn dây giữ vật, nên lực kéo bằng $W/2$. (c) Một palăng có bốn đoạn dây trên khối ròng rọc động: lực kéo bằng $W/4$. Bên dưới mỗi hình: giản đồ lực của khối ròng rọc động cùng vật.
:::

Hãy nhìn khối ròng rọc động ở hình (c) của @fig:pulley-systems. Nó đi lên đều, nên hợp lực tác dụng lên nó bằng không. Bốn đoạn của cùng một dây lí tưởng giữ nó, và mỗi đoạn có lực căng $F_T$ của dây. Vậy $4F_T = W$, và bạn kéo bằng $W/4$. Với $n$ đoạn dây trên khối ròng rọc động, lực kéo bằng $W/n$. Một người thợ máy có thể nâng một động cơ ô tô 80 kg, nặng 785 N, chỉ với lực kéo 196 N.

[Palăng]{.idx key="palăng"} không cho không ai cái gì. Để nâng vật lên 1 m, mỗi đoạn trong bốn đoạn dây phải ngắn đi 1 m, nên bạn phải kéo 4 m dây qua tay. Một phần tư lực trên quãng đường gấp bốn: Chương 6 chỉ ra rằng công vẫn như nhau.

## Dây quấn quanh cọc

Người thủy thủ ở đầu mục giữ được con thuyền theo cách này. Lực anh kéo ở đầu tự do nhỏ, và lực ma sát giữa dây và cọc giữ phần còn lại. Hiệu ứng này tăng rất nhanh theo số vòng dây.

Xét một sợi dây quấn quanh một cái cọc tròn cố định, như trong @fig:rope-element. Tải kéo một đầu với lực căng $F_{T,1}$, còn bạn giữ đầu kia với lực căng nhỏ hơn $F_{T,2}$. Gọi $\theta$ là góc ôm của dây, tính bằng radian: một vòng đủ là $2\pi$. Xét một đoạn dây ngắn tiếp xúc với cọc, ứng với góc nhỏ $\mathrm{d}\theta$.

::: figure fig:rope-element {fig=m1-04-rope-element width=0.9}
(a) Một sợi dây quấn quanh cọc, với góc ôm $\theta$, lực kéo của tải $F_{T,1}$ và lực giữ $F_{T,2}$. (b) Giản đồ lực của một đoạn dây ngắn ứng với góc $\mathrm{d}\theta$. Hình vẽ các lực căng $F_T$ và $F_T + \mathrm{d}F_T$ ở hai đầu đoạn dây, phản lực pháp tuyến $\mathrm{d}F_N$ của cọc hướng ra ngoài và lực ma sát $\mathrm{d}F_f$ dọc theo mặt cọc.
:::

::: derivation der:capstan (Phương trình tời)
Đoạn dây ứng với $\mathrm{d}\theta$ có lực căng $F_T$ ở một đầu và $F_T + \mathrm{d}F_T$ ở đầu kia. Hai lực căng hướng theo dây, và lệch nhau một góc $\mathrm{d}\theta$. Các thành phần hướng vào cọc của chúng cộng lại thành $F_T\,\mathrm{d}\theta$, tới bậc nhất, và phản lực pháp tuyến của cọc cân bằng với chúng: $\mathrm{d}F_N = F_T\,\mathrm{d}\theta$. Dọc theo mặt cọc, hiệu các lực căng $\mathrm{d}F_T$ được lực ma sát nghỉ cân bằng. Ngay lúc sắp trượt, lực ma sát đạt giá trị lớn nhất $\mu_s\,\mathrm{d}F_N$, nên
$$ \mathrm{d}F_T = \mu_s F_T\,\mathrm{d}\theta, \qquad \frac{\mathrm{d}F_T}{F_T} = \mu_s\,\mathrm{d}\theta. $$
Lấy tích phân từ đầu giữ, nơi lực căng là $F_{T,2}$ và góc bằng 0, đến đầu có tải, tại góc $\theta$: $\ln(F_{T,1}/F_{T,2}) = \mu_s\theta$. Vậy
$$ F_{T,1} = F_{T,2}\,e^{\mu_s\theta}. $$ {#eq:capstan}
Hai vế đều có đơn vị của lực, còn $\mu_s\theta$ không có đơn vị, đúng như đối số của hàm mũ phải thế.
:::

@eq:capstan là **phương trình tời** (capstan equation). Tời là cái trống trên tàu mà thủy thủ quay để kéo dây hay xích neo lên. Phương trình cho tải lớn nhất mà một lực giữ $F_{T,2}$ có thể giữ được. Có ba điều ở nó có thể làm bạn ngạc nhiên. Bán kính của cọc không có mặt trong phương trình. Tải tăng theo hàm mũ của góc, nên mỗi vòng thêm vào nhân tải lên cùng một thừa số $e^{2\pi\mu_s}$. Và thừa số đó lớn: với $\mu_s = 0{,}30$, một vòng cho thừa số 6,6, còn ba vòng cho 286. @fig:capstan-curve vẽ thừa số này theo số vòng dây.

::: figure fig:capstan-curve {fig=m1-04-capstan-curve width=0.85}
Tỉ số lớn nhất $F_{T,1}/F_{T,2}$ giữa tải và lực giữ, theo số vòng dây quấn quanh cọc, với $\mu_s = 0{,}20$; 0,30 và 0,50. Trục đứng có thang logarit, nên mỗi đường cong là một đường thẳng: mỗi vòng nhân tỉ số lên $e^{2\pi\mu_s}$.
:::

::: example ex:boat-post (Số vòng dây trên cọc)
Trong gió mạnh, một con thuyền kéo dây neo của nó với lực 4,0 kN. Dây vòng quanh một cái cọc gỗ trên bến, với $\mu_s = 0{,}30$ giữa dây và cọc. Bạn có thể giữ đầu tự do bằng lực 50 N. Bạn cần bao nhiêu vòng dây?

@fig:ex-boat-post vẽ cái cọc nhìn từ trên xuống. Tỉ số của hai lực căng là $\qty{4000}{N} / \qty{50}{N} = 80$. @eq:capstan cho
$$ \theta = \frac{\ln 80}{\mu_s} = \frac{4.382}{0.30} = \qty{14.6}{rad} = 2.32\ \text{turns}. $$
Tức là 2,32 vòng. Vậy bạn cần ít nhất 2,3 vòng. Hai vòng rưỡi giữ được thuyền, và ba vòng thì an toàn hơn. Với ba vòng, lực 50 N giữ được tới $\qty{50}{N} \times e^{0{,}30 \times 6\pi} = \qty{14}{kN}$.

Kiểm tra: với $\mu_s = 0$, công thức cho $F_{T,1} = F_{T,2}$, tức là ròng rọc lí tưởng. Khi không có ma sát, cái cọc chỉ đổi hướng của dây.
:::

::: figure fig:ex-boat-post {fig=m1-04-ex-boat-post width=0.7}
@ex:boat-post. Cái cọc nhìn từ trên xuống, với sợi dây quấn quanh. Con thuyền kéo một đầu với lực 4,0 kN, và một bàn tay giữ đầu kia với lực 50 N. Dây ôm cọc một góc $\theta$.
:::

Phương trình này cũng dùng được theo chiều ngược lại. Khi bạn hạ một vật nặng bằng dây vắt qua một thanh cố định, vật kéo với lực $F_{T,1}$, và bạn chỉ cần $F_{T,1}e^{-\mu_k\theta}$ để thả nó xuống từ từ, lúc này với ma sát trượt. Người leo núi dùng điều này để thả nhau xuống bằng một lực kéo nhỏ, và thiết bị hãm dây (belay) là một cái cọc nhỏ có góc ôm lớn.

::: check chk:tension
1. Một dây lí tưởng kéo một cái hộp 10 kg trên sàn không ma sát, với gia tốc $\qty{2.0}{m/s^2}$. Tìm lực căng. Lực căng có như nhau ở hai đầu dây không?
2. Một palăng có ba đoạn dây trên khối ròng rọc động. Lực kéo bao nhiêu thì nâng đều được một vật nặng 600 N?
3. Với $\mu_s = 0{,}20$, cần bao nhiêu vòng dây đủ quanh một cái cọc để giữ một tải gấp 10 lần lực giữ?
:::
