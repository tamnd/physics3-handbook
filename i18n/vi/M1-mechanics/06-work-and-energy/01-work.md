---
title: Công
source: content/M1-mechanics/06-work-and-energy/01-work.md
source_hash: "64cfdd17"
translator: agent:m1ch06
reviewed_by: ""
---

Bạn dùng một sợi dây kéo chiếc xe trượt tuyết trên mặt tuyết phẳng, như trên @fig:work-constant-force. Sợi dây kéo đồng thời lên trên và về phía trước. Chỉ phần kéo về phía trước làm xe đi tới; phần kéo lên trên chỉ làm xe ép xuống mặt tuyết ít hơn. Nếu bạn kéo thẳng lên, xe hoàn toàn không đi tới, dù bạn kéo mạnh đến đâu. Một đại lượng hữu ích để đo tác dụng của lực lên chuyển động phải chỉ tính phần lực dọc theo chuyển động. Đại lượng đó cũng phải tăng theo quãng đường mà lực tác dụng. Đại lượng ấy là công của lực.

::: figure fig:work-constant-force {fig=m1-06-work-constant-force width=1}
(a) Một chiếc xe trượt tuyết được kéo bằng sợi dây hợp với mặt tuyết góc $\theta$, và đi được độ dịch chuyển $\Delta\mathbf{r}$. (b) Giản đồ lực của xe: lực căng $\mathbf{F}_T$, trọng lượng $\mathbf{F}_g$, phản lực pháp tuyến $\mathbf{F}_N$ và lực ma sát $\mathbf{F}_f$. Chỉ phần $F_T\cos\theta$ của lực căng nằm dọc theo chuyển động.
:::

## Công của lực không đổi

::: definition def:work (Công của lực không đổi)
Một lực không đổi $\mathbf{F}$ tác dụng lên một vật trong khi vật đi được độ dịch chuyển $\Delta\mathbf{r}$. **Công** của lực lên vật là tích vô hướng
$$ W = \mathbf{F}\cdot\Delta\mathbf{r} = F\,\lvert\Delta\mathbf{r}\rvert\cos\theta , $$ {#eq:work-constant}
trong đó $\theta$ là góc giữa $\mathbf{F}$ và $\Delta\mathbf{r}$. Đơn vị SI của công là [jun]{.idx}: $\qty{1}{J} = \qty{1}{N m} = \qty{1}{kg m^2/s^2}$.
:::

Cả hai dạng của @eq:work-constant đều chỉ tính phần lực dọc theo chuyển động, đúng như ta muốn. Tích vô hướng trong math3:S23, Chương 3, bằng độ dài của một vectơ nhân với độ dài cái bóng của vectơ kia trên nó. Vậy $W$ bằng độ lớn của độ dịch chuyển nhân với phần $F\cos\theta$ của lực dọc theo độ dịch chuyển, hoặc bằng độ lớn của lực nhân với phần của độ dịch chuyển dọc theo lực. Theo các thành phần, $W = F_x\Delta x + F_y\Delta y + F_z\Delta z$.

Công là một số, không phải một vectơ, và công có dấu. @fig:work-sign cho thấy ba trường hợp. Khi lực có một phần dọc theo chuyển động ($\theta < 90^\circ$), công dương: lực có xu hướng làm vật nhanh lên. Khi lực vuông góc với chuyển động, công bằng không: lực có thể làm vật đổi hướng nhưng không làm thay đổi tốc độ của vật. Khi lực có một phần ngược chiều chuyển động ($\theta > 90^\circ$), công âm: lực có xu hướng làm vật chậm lại. Vật có nhanh lên hay không còn tùy vào tất cả các lực cùng tác dụng. Trong @ex:sledge-work dưới đây, dây kéo thực hiện công dương, nhưng xe trượt vẫn giữ nguyên tốc độ. @sec:kinetic-energy làm cho điều này trở nên chính xác.

::: figure fig:work-sign {fig=m1-06-work-sign width=1}
Dấu của công. (a) Một lực có một phần dọc theo độ dịch chuyển thực hiện công dương. (b) Một lực vuông góc với độ dịch chuyển không thực hiện công. (c) Một lực có một phần ngược chiều độ dịch chuyển thực hiện công âm.
:::

Mỗi lực tác dụng lên vật thực hiện công riêng của mình, nên hãy luôn nói rõ công của lực nào, lên vật nào. Xe trượt tuyết chịu bốn lực, vậy có bốn công. Tổng của chúng là [công toàn phần]{.idx} $W_\text{net}$. Vì tích vô hướng có tính tuyến tính, khi các lực không đổi thì công toàn phần cũng là công của hợp lực: $W_\text{net} = \mathbf{F}_\text{net}\cdot\Delta\mathbf{r}$.

::: example ex:sledge-work (Công lên chiếc xe trượt tuyết)
Bạn kéo một chiếc xe trượt tuyết khối lượng $m = \qty{20}{kg}$ đi được $d = \qty{50}{m}$ trên mặt tuyết phẳng với tốc độ không đổi. Sợi dây hợp với mặt tuyết góc $\theta = 30^\circ$, và $\mu_k = 0{,}10$. Tìm lực căng và công của từng lực.

*Ước lượng.* Trọng lượng vào khoảng \qty{200}{N}, và lực ma sát bằng một phần mười trọng lượng, tức \qty{20}{N}. Theo phương mặt tuyết, lực căng phải cân bằng lực ma sát, nên công của sợi dây vào khoảng $\qty{20}{N}\times \qty{50}{m} = \qty{1000}{J}$.

*Lời giải.* Chọn trục $x$ theo chiều chuyển động và trục $y$ hướng lên, như trên @fig:work-constant-force. Tốc độ không đổi, nên hợp lực bằng không. Theo $y$: $F_N + F_T\sin\theta - mg = 0$, nên $F_N = mg - F_T\sin\theta$. Theo $x$: $F_T\cos\theta - \mu_k F_N = 0$. Thay phương trình thứ nhất vào phương trình thứ hai rồi giải ra $F_T$:
$$ F_T = \frac{\mu_k mg}{\cos\theta + \mu_k\sin\theta} = \frac{0.10 \times \qty{20}{kg} \times \const{g}}{0.866 + 0.050} = \qty{21.4}{N} . $$
Công của lực căng là $W_T = F_T d\cos\theta = 21{,}4 \times 50 \times \qty{0.866}{J} = \qty{927}{J}$. Lực ma sát hướng ngược chiều chuyển động, nên $W_f = -\mu_k F_N d = -\qty{927}{J}$. Trọng lượng và phản lực pháp tuyến vuông góc với chuyển động, nên chúng không thực hiện công. Công toàn phần bằng không.

*Kiểm tra.* Đơn vị: $\mathrm{N}\times\mathrm{m} = \mathrm{J}$. Lực căng gần với giá trị ước lượng. Công toàn phần bằng không, và tốc độ không đổi: @sec:kinetic-energy cho thấy đây không phải là chuyện ngẫu nhiên.
:::

## Công của lực thay đổi

Phần lớn các lực thay đổi khi vật chuyển động. Lò xo càng bị kéo giãn thì kéo lại càng mạnh, và một chiếc ô tô trên đường đồi chịu trọng lượng của nó theo một góc khác so với mặt đường tại mỗi điểm. Ta chia đường đi thành những đoạn ngắn, đủ nhỏ để lực gần như không đổi trên mỗi đoạn. Công trên đoạn $\Delta\mathbf{r}_i$ xấp xỉ bằng $\mathbf{F}_i\cdot\Delta\mathbf{r}_i$, và công trên toàn bộ đường đi xấp xỉ bằng tổng của các công đó. Khi các đoạn nhỏ dần, tổng trở thành một tích phân dọc theo đường đi.

::: definition def:work-line-integral (Công trên một đường đi)
Một lực $\mathbf{F}(\mathbf{r})$ tác dụng lên một vật chuyển động dọc theo đường đi $C$ từ điểm A đến điểm B. Công của lực là [tích phân đường]{.idx}
$$ W_{A\to B} = \int_C \mathbf{F}\cdot\mathrm{d}\mathbf{r} = \int_C (F_x\,\mathrm{d}x + F_y\,\mathrm{d}y + F_z\,\mathrm{d}z) . $$ {#eq:work-line-integral}
:::

math3:N2, Chương 12, định nghĩa tích phân đường và chỉ ra cách tính: viết đường đi dưới dạng $\mathbf{r}(u)$ theo một tham số $u$, rồi lấy tích phân của $\mathbf{F}(\mathbf{r}(u))\cdot\mathbf{r}'(u)$ theo $u$. Với một vật chuyển động dọc theo trục $x$ dưới tác dụng của lực $F_x(x)$, tích phân này là một tích phân thông thường,
$$ W = \int_{x_A}^{x_B} F_x(x)\,\mathrm{d}x , $$ {#eq:work-one-dimension}
và công là diện tích có dấu dưới đồ thị của $F_x$ theo $x$, như @fig:force-distance-area cho thấy. Phần diện tích phía trên trục được tính là dương, phần phía dưới trục được tính là âm.

::: figure fig:force-distance-area {fig=m1-06-force-distance-area width=1}
(a) Công của một lực thay đổi dọc theo trục $x$ là diện tích dưới đồ thị của $F_x(x)$. Các dải mảnh là các số hạng $F_x\,\Delta x$ của tổng. (b) Lực $kx$ của bàn tay kéo giãn một lò xo có $k = \qty{200}{N/m}$ là một đường thẳng. Công mà bàn tay thực hiện từ \qty{0.10}{m} đến \qty{0.30}{m} là diện tích của hình thang được tô đậm, bằng \qty{8.0}{J}.
:::

::: example ex:spring-work (Công để kéo giãn một lò xo)
Một lò xo có $k = \qty{200}{N/m}$ đang bị kéo giãn một đoạn $x_1 = \qty{0.10}{m}$. Bạn kéo giãn nó thêm, thật chậm, đến $x_2 = \qty{0.30}{m}$. Bạn thực hiện một công bằng bao nhiêu, và lò xo thực hiện lên tay bạn một công bằng bao nhiêu?

*Ước lượng.* Lực tăng từ \qty{20}{N} lên \qty{60}{N}, nên giá trị trung bình của lực vào khoảng \qty{40}{N}, trên quãng đường \qty{0.20}{m}: khoảng \qty{8}{J}.

*Lời giải.* Để giữ đầu lò xo đứng yên tại một vị trí $x$ bất kì, tay bạn kéo với lực $F_x = +kx$ (Chương 4, định luật Hooke). Theo @eq:work-one-dimension,
$$ W_\text{hand} = \int_{x_1}^{x_2} kx\,\mathrm{d}x = \tfrac12 k\left(x_2^2 - x_1^2\right) = \tfrac12 \times 200 \times (0.090 - 0.010)\,\mathrm{J} = \qty{8.0}{J} . $$ {#eq:work-spring}
Theo định luật 3 Newton, lò xo kéo tay bạn với lực $-kx$, và thực hiện công $W_\text{spring} = -\qty{8.0}{J}$.

*Kiểm tra.* $\mathrm{N/m}\times\mathrm{m^2} = \mathrm{N\,m} = \mathrm{J}$. Kết quả là diện tích của hình thang trên @fig:force-distance-area(b), và nó khớp với ước lượng vì lực tuyến tính theo $x$.
:::

Từ \qty{0.10}{m} đến \qty{0.30}{m}, lò xo giãn thêm một đoạn gấp đôi đoạn từ 0 đến \qty{0.10}{m}. Thế nhưng công không chỉ gấp đôi. Công lớn gấp tám lần, vì lò xo càng dài thì lực càng lớn.

## Công của trọng lực trên một đường đi bất kì

Lên đồi theo con đường dài và thoai thoải có tốn ít công chống lại trọng lực hơn theo con đường ngắn và dốc không? Gần mặt đất, trọng lượng $\mathbf{F}_g = m\mathbf{g} = -mg\,\hat{\mathbf{y}}$ như nhau tại mọi điểm. Một quả bóng đi từ A đến B theo một đường bất kì, như trên @fig:work-gravity-path. Trên mỗi đoạn ngắn $\mathrm{d}\mathbf{r} = (\mathrm{d}x, \mathrm{d}y, \mathrm{d}z)$, công bằng $\mathbf{F}_g\cdot\mathrm{d}\mathbf{r} = -mg\,\mathrm{d}y$, vì trọng lượng không có thành phần theo $x$ hay $z$. Cộng các đoạn lại:
$$ W_g = \int_C (-mg)\,\mathrm{d}y = -mg\,(y_B - y_A) = -mg\,\Delta y . $$ {#eq:work-gravity}
Các phần đi ngang của đường đi không được tính. Một quả bóng rơi thẳng xuống \qty{2}{m} và một quả bóng lăn xuống \qty{2}{m} theo một máng nghiêng dài uốn khúc nhận cùng một công của trọng lực, bằng $mg \times \qty{2}{m}$. Một đường đi lên rồi đi xuống trở lại nhận công dương trên đoạn đi xuống và một công âm có cùng độ lớn trên đoạn đi lên.

::: figure fig:work-gravity-path {fig=m1-06-work-gravity-path width=1 interactive=work-gravity-path}
Hai đường đi từ A đến B trong một mặt phẳng thẳng đứng. Trên mỗi đoạn ngắn, trọng lượng thực hiện công $-mg\,\mathrm{d}y$, nên công của trọng lực trên cả hai đường đều bằng $-mg\,\Delta y$. Trên trang web, bạn tự vẽ đường đi của mình; công của trọng lực vẫn giữ nguyên, còn công của lực ma sát thì không.
:::

## Công của lực ma sát phụ thuộc vào đường đi

Bạn hãy đẩy một cái hộp nặng sang đầu kia căn phòng, rồi đẩy nó trở lại. Hộp nằm đúng chỗ cũ, nhưng cả hai lượt bạn đều phải tốn công để thắng ma sát. Khác với công của trọng lực, công của [lực ma sát trượt]{.idx key="ma sát!công của"} không triệt tiêu khi vật quay về. Trên sàn nằm ngang, độ lớn của lực này là $F_{f,k} = \mu_k F_N$, và nó luôn hướng ngược chiều vận tốc. Trên mỗi đoạn của đường đi, nó thực hiện công $-F_{f,k}\,\lvert\mathrm{d}\mathbf{r}\rvert = -F_{f,k}\,\mathrm{d}s$, trong đó $\mathrm{d}s$ là chiều dài của đoạn. Khi $F_{f,k}$ như nhau tại mọi điểm,
$$ W_f = -F_{f,k}\,s , $$ {#eq:work-friction}
trong đó $s$ là quãng đường đi được dọc theo đường đi, không phải độ lớn của độ dịch chuyển. @fig:work-friction-path cho thấy một cái hộp được đẩy trên sàn từ A đến B theo hai đường. Đi đường dài hơn thì tốn nhiều công hơn để thắng ma sát. Khi hộp trở về A, độ dịch chuyển của nó bằng không, nhưng lực ma sát đã thực hiện công âm trên từng đoạn của đường đi.

::: figure fig:work-friction-path {fig=m1-06-work-friction-path width=1}
Một cái hộp được dịch chuyển trên sàn nhám từ A đến B, nhìn từ trên xuống. Đường thẳng dài \qty{4}{m}, còn đường gấp khúc dài \qty{6}{m}. Lực ma sát thực hiện công tỉ lệ với chiều dài đường đi: $-F_{f,k} s$.
:::

Sự khác nhau này giữa trọng lực và lực ma sát là chủ đề của @sec:conservative-forces. Nó quyết định một lực có thể tích trữ năng lượng hay không.

## Giới hạn của mô hình

@eq:work-constant và @eq:work-line-integral coi vật là một chất điểm: lực tác dụng tại chỗ vật đang ở, và vật dịch chuyển một đoạn $\mathrm{d}\mathbf{r}$. Với một vật bị biến dạng hay quay, ta phải dùng độ dịch chuyển của điểm đặt lực. Khi bạn đẩy vào tường để lấy đà, tường tác dụng lực lên tay bạn, nhưng tay bạn không dịch chuyển trong lúc còn chạm tường. Tường không thực hiện công lên bạn, dù cơ thể bạn nhanh lên. @sec:energy-of-systems xét những hệ như vậy.

::: check chk:work
1. Bạn bê một cái hộp \qty{10}{kg} đi ngang qua phòng ở độ cao không đổi, với tốc độ không đổi. Lực của hai tay bạn thực hiện lên hộp một công bằng bao nhiêu?
2. Một lực $\mathbf{F} = (3, 4)\,\mathrm{N}$ tác dụng trong khi một vật đi được độ dịch chuyển $\Delta\mathbf{r} = (2, -1)\,\mathrm{m}$. Tìm công của lực.
3. Một người leo núi khối lượng \qty{70}{kg} leo lên cao \qty{600}{m} theo một con đường uốn khúc dài \qty{5}{km}. Trọng lực thực hiện lên người đó một công bằng bao nhiêu?
4. Một lực trên trục $x$ có $F_x = \qty{6}{N}$ từ $x = 0$ đến $x = \qty{2}{m}$, rồi giảm tuyến tính về không tại $x = \qty{4}{m}$. Tìm công của lực từ 0 đến \qty{4}{m}.
:::
