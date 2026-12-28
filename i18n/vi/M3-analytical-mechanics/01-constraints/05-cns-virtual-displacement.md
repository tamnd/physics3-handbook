---
title: Dịch chuyển ảo và phản lực liên kết
source: content/M3-analytical-mechanics/01-constraints/05-cns-virtual-displacement.md
source_hash: "d53013a5"
translator: agent:m1ch12
reviewed_by: ""
---

Dây của vòng dây không sinh công lên hạt cườm, và sợi dây của máy Atwood không sinh công tổng cộng lên hai vật. Cả hai điều đó giúp phương pháp năng lượng dùng được trong @sec:cns-generalized-coordinates và @sec:cns-holonomic. Có một quy tắc chung đứng sau chúng không? Mục này tìm ra nó. Quy tắc cần một loại dịch chuyển mới, loại mà các liên kết cho phép tại một thời điểm duy nhất.

## Một dịch chuyển tại một thời điểm đứng yên

Hãy tách lực lên mỗi hạt $i$ thành hai phần. [Lực hoạt động]{.idx} $\mathbf{F}_i^{(\mathrm{a})}$ được cho trước, như trọng lực hay lực kéo của một lò xo. [Phản lực liên kết]{.idx} $\mathbf{F}_i^{(\mathrm{c})}$ là bất kì lực nào giữ cho các liên kết được thỏa mãn, như lực đẩy của dây. Định luật II Newton cho mỗi hạt được viết là $\mathbf{F}_i^{(\mathrm{a})} + \mathbf{F}_i^{(\mathrm{c})} = m_i\ddot{\mathbf{r}}_i$.

Một **dịch chuyển ảo** là một tập các thay đổi nhỏ $\delta\mathbf{r}_i$ của các vị trí mà các liên kết cho phép, tất cả được thực hiện tại một thời điểm cố định. Không có gì chuyển động trong lúc đó, và không có thời gian nào trôi qua. Nó so sánh cấu hình với các cấu hình lân cận tại cùng một thời điểm. Theo các tọa độ suy rộng, hãy thay đổi mỗi $q_j$ một lượng $\delta q_j$ và giữ $t$ cố định trong @eq:cns-positions:

$$
\delta\mathbf{r}_i = \sum_{j=1}^{n} \frac{\partial\mathbf{r}_i}{\partial q_j}\,\delta q_j .
$$ {#eq:cns-virtual-displacement}

Kí hiệu $\delta$ đánh dấu một thay đổi ảo, như $\mathrm{d}$ đánh dấu một thay đổi thực. Một dịch chuyển thực trong thời gian $\mathrm{d}t$ suy ra từ @eq:cns-velocity:

$$
\mathrm{d}\mathbf{r}_i = \sum_{j=1}^{n} \frac{\partial\mathbf{r}_i}{\partial q_j}\,\mathrm{d}q_j + \frac{\partial\mathbf{r}_i}{\partial t}\,\mathrm{d}t .
$$ {#eq:cns-real-displacement}

Hai dịch chuyển khác nhau ở số hạng cuối, là chuyển động của chính các liên kết. Khi các liên kết cố định, mọi dịch chuyển thực cũng là một dịch chuyển ảo. Khi một liên kết chuyển động, dịch chuyển thực không phải là dịch chuyển ảo.

Vòng dây quay của @sec:cns-holonomic cho thấy sự khác nhau đó (@fig:cns-virtual-real). Trong thời gian $\mathrm{d}t$, hạt cườm trượt dọc theo vòng dây, và vòng dây mang nó quay quanh trục một đoạn $R\Omega\sin\theta\,\mathrm{d}t$. Vì vậy dịch chuyển thực rời khỏi đường tròn mà vòng dây nằm trên đó lúc đầu. Một dịch chuyển ảo giữ vòng dây đứng yên tại chỗ. Nó dời hạt cườm một đoạn $R\,\delta\theta$ dọc theo dây như dây đang nằm tại thời điểm đó.

::: figure fig:cns-virtual-real {fig=m3-01-virtual-real width=0.75}
Vòng dây quay nhìn từ trên xuống, tại hai thời điểm. Dịch chuyển thực $\mathrm{d}\mathbf{r}$ của hạt cườm trong thời gian $\mathrm{d}t$ có một phần dọc theo vòng dây và một phần quanh trục, vì vòng dây chuyển động. Dịch chuyển ảo $\delta\mathbf{r}$ nằm dọc theo vòng dây như nó đang nằm tại một thời điểm. Lực đẩy của vòng dây nhẵn vuông góc với dây, nên nó không sinh công trong $\delta\mathbf{r}$.
:::

## Những lực không sinh công ảo

Bây giờ hãy tính công của các phản lực liên kết trong một dịch chuyển ảo, tức [công ảo]{.idx} của chúng, cho các liên kết đã gặp đến nay (@fig:cns-ideal).

Một dây hay một mặt nhẵn đẩy vuông góc với chính nó, dọc theo pháp tuyến của nó. Một dịch chuyển ảo của một hạt cườm trên nó nằm dọc theo dây hay mặt đó. Vì vậy $\mathbf{F}^{(\mathrm{c})}\cdot\delta\mathbf{r} = 0$. Điều này cũng đúng cho vòng dây quay: tại mỗi thời điểm, lực đẩy của nó vuông góc với dây, dù dây đang đi về đâu.

Một thanh cứng nhẹ nối hai hạt kéo hoặc đẩy chúng bằng hai lực bằng nhau và ngược chiều dọc theo thanh, $\lambda(\mathbf{r}_2 - \mathbf{r}_1)$ lên hạt 2 và $-\lambda(\mathbf{r}_2 - \mathbf{r}_1)$ lên hạt 1. Công ảo của chúng là

$$
\lambda(\mathbf{r}_2 - \mathbf{r}_1)\cdot(\delta\mathbf{r}_2 - \delta\mathbf{r}_1) = \tfrac12\lambda\,\delta\lvert\mathbf{r}_2 - \mathbf{r}_1\rvert^2 = 0 ,
$$

vì thanh giữ khoảng cách không đổi. Mỗi lực đều sinh công, nhưng hai công triệt tiêu nhau.

Một sợi dây nhẹ vắt qua một ròng rọc nhẵn kéo lên hai vật của máy Atwood với cùng một lực căng. Một dịch chuyển ảo dời một vật lên một đoạn $\delta y$ và vật kia xuống một đoạn $\delta y$, nên hai công triệt tiêu nhau, như trong @ex:cns-atwood.

Một vật [[rolling-without-slipping|lăn không trượt]] có điểm tiếp xúc đứng yên trong một khoảnh khắc (@def:rolling-without-slipping). Lực ma sát và phản lực pháp tuyến của mặt đất tác dụng tại điểm đó, và một dịch chuyển ảo thỏa mãn liên kết lăn để điểm đó ở nguyên chỗ cũ. Vì vậy hai lực không sinh công ảo. M1 đã thấy rằng ma sát nghỉ không sinh công lên một vật lăn; đây là cùng một sự kiện.

::: figure fig:cns-ideal {fig=m3-01-ideal width=1}
Bốn liên kết lí tưởng, với các phản lực liên kết vẽ nét đứt và một dịch chuyển ảo vẽ nét chấm. (a) Một mặt nhẵn: lực đẩy vuông góc với $\delta\mathbf{r}$. (b) Một thanh cứng: hai lực ngược chiều nhau, và thanh giữ nguyên chiều dài. (c) Một sợi dây vắt qua một ròng rọc nhẵn: một vật đi lên bao nhiêu thì vật kia đi xuống bấy nhiêu. (d) Một bánh xe lăn: điểm tiếp xúc không chuyển động.
:::

Trong mỗi trường hợp, tổng công ảo của các phản lực liên kết bằng không:

$$
\sum_{i=1}^{N} \mathbf{F}_i^{(\mathrm{c})}\cdot\delta\mathbf{r}_i = 0 \quad \text{với mọi dịch chuyển ảo.}
$$ {#eq:cns-ideal}

Các liên kết có lực tuân theo @eq:cns-ideal là các **liên kết lí tưởng**. Mặt nhẵn, thanh cứng, dây nhẹ vắt qua ròng rọc nhẵn và chuyển động lăn không trượt là lí tưởng. Ma sát trượt thì không. Một khối trượt trên một sàn nhám có thể được dời dọc theo sàn trong một dịch chuyển ảo, và ma sát hướng ngược chuyển động đó, nên công ảo của nó âm. Các phương pháp của chương này coi một lực ma sát như thế là một lực hoạt động, với độ lớn $\mu_\mathrm{k}F_\mathrm{N}$ của M1.

@eq:cns-ideal không suy ra từ các định luật Newton. Nó là một phát biểu về các liên kết, đúng cho các liên kết đã kể và cho mọi liên kết khác mà tập này dùng. Nó cũng là sự kiện duy nhất về các phản lực liên kết mà phần còn lại của chương cần đến.

## Công thực trên một liên kết chuyển động

Vòng dây quay dường như phá vỡ quy tắc. Trong @sec:cns-holonomic, nó đã sinh công lên hạt cườm, và động cơ đã trả cho công đó. Không có mâu thuẫn nào. Lực đẩy của vòng dây nhẵn có hai phần: một phần dọc theo bán kính của vòng dây, và một phần theo phương ngang, cắt ngang mặt phẳng của vòng dây. Cả hai đều vuông góc với dây, nên cả hai đều không sinh công ảo. Nhưng vòng dây chuyển động ngang với tốc độ $R\Omega\sin\theta$, và lực đẩy ngang sinh công thực với tốc độ bằng tốc độ đó nhân với độ lớn của nó.

Vậy một liên kết lí tưởng không sinh công ảo, nhưng nó vẫn có thể sinh công thực. Với một liên kết cố định, hai phát biểu là một, vì khi đó một dịch chuyển thực là một dịch chuyển ảo. Với một liên kết chuyển động, chỉ phát biểu thứ nhất đúng. Đó là lí do phương pháp năng lượng thất bại với vòng dây quay, và là lí do các phương pháp của hai mục tiếp theo dùng được cho nó.

::: check chk:cns-virtual
1. Một hạt cườm trượt trên một dây thẳng cố định nghiêng $30^\circ$. Hãy mô tả các dịch chuyển ảo của nó. Dịch chuyển thực của nó có phải là một trong số đó không?
2. Dây của câu 1 được một thang máy mang lên với tốc độ không đổi. Dịch chuyển thực của hạt cườm bây giờ có phải là một dịch chuyển ảo không?
3. Một quả bóng lăn không trượt xuống một mặt dốc. Những lực nào lên nó không sinh công ảo, và lực nào có sinh công ảo?
4. Một khối trượt xuống một mặt dốc nhám. Liên kết có lí tưởng không? Các phương pháp của chương này xử lí lực ma sát như thế nào?
:::
