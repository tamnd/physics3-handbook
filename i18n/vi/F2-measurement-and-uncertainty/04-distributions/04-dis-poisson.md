---
title: Phép đếm
source: content/F2-measurement-and-uncertainty/04-distributions/04-dis-poisson.md
source_hash: "a44c96cd"
translator: agent
reviewed_by: ""
---

Một ống đếm Geiger kêu tách khi một hạt gây ion hóa đi qua ống của nó. Ở phông, xa mọi nguồn, các tiếng tách đến từ tia vũ trụ, từ radon trong không khí và từ các vết nguyên tử phóng xạ trong tường. Mỗi tiếng tách là một sự kiện riêng, và các sự kiện không chờ nhau. @fig:dis-clicks cho thấy các tiếng tách mô phỏng trên một trục thời gian, với tốc độ đều 0,5 lần mỗi giây. Đếm trong các khoảng thời gian 10 s, chúng cho trung bình 5, nhưng 2 trong một khoảng thời gian và 9 trong một khoảng khác. Độ tản này không phải lỗi của ống đếm. Nó thuộc về chính các sự kiện.

::: figure fig:dis-clicks {fig=f2-04-clicks width=1}
Các tiếng tách mô phỏng của một ống đếm với tốc độ đều 0,5 lần mỗi giây. (a) Các tiếng tách trong 120 s, dưới dạng các vạch trên một trục thời gian, chia thành mười hai khoảng thời gian 10 s, với số đếm của mỗi khoảng ghi bên trên. (b) Biểu đồ tần số của mười hai số đếm.
:::

## Phân bố Poisson

Giả sử ba điều kiện được thỏa mãn. Các sự kiện độc lập: một sự kiện không làm sự kiện tiếp theo dễ hay khó xảy ra hơn. Tốc độ $R$ không đổi trong suốt lần đếm. Và trong một thời gian $\mathrm{d}t$ đủ ngắn, xác suất của một sự kiện là $R\,\mathrm{d}t$, còn hai sự kiện trong $\mathrm{d}t$ thì ít có khả năng hơn nhiều. Khi đó số sự kiện $k$ trong một thời gian $t$ tuân theo phân bố Poisson với giá trị trung bình $\mu = Rt$:
$$ P(k) = \frac{\mu^k e^{-\mu}}{k!} , \qquad k = 0, 1, 2, \ldots $$ {#eq:dis-poisson}
Giá trị trung bình và phương sai của nó bằng nhau,
$$ \bar{k} = \mu , \qquad \sigma^2 = \mu , $$ {#eq:dis-poisson-variance}
nên độ lệch chuẩn của một số đếm là căn bậc hai của giá trị trung bình của nó. Một con số duy nhất xác định toàn bộ phân bố. @fig:dis-poisson-means cho thấy nó với ba giá trị trung bình. Tại $\mu = 1$, số đếm không có khả năng như số đếm một, 0,368. Tại $\mu = 4$, hình dạng nghiêng về bên phải. Tại $\mu = 20$, nó gần với một phân bố Gauss có $\sigma = \sqrt{20} = 4{,}5$.

::: figure fig:dis-poisson-means {fig=f2-04-poisson-means width=1 interactive=poisson-counts}
Các xác suất Poisson của @eq:dis-poisson cho các giá trị trung bình $\mu = 1$, 4 và 20, dưới dạng các cột, tính từ công thức. Bên cạnh các cột của $\mu = 20$ có vẽ một đường Gauss nét đứt với giá trị trung bình 20 và độ lệch chuẩn $\sqrt{20}$.
:::

## Độ bất định của một số đếm

Các quy tắc của việc đếm sự kiện, cùng với độ tản của chúng, được gọi là **thống kê số đếm**. Kết quả chính của chúng đến từ @eq:dis-poisson-variance. Nếu bạn đếm được $N$ sự kiện trong một lần, $N$ là ước lượng của bạn cho $\mu$, và độ bất định chuẩn của số đếm là
$$ u(N) = \sqrt{N} . $$ {#eq:dis-sqrt-n}
Bạn có được một độ bất định từ một lần đếm duy nhất, không cần lặp lại, vì phân bố chỉ có một tham số. Độ bất định tương đối $1/\sqrt{N}$ giảm khi bạn đếm lâu hơn: 100 số đếm cho 10 phần trăm, 10 000 số đếm cho 1 phần trăm.

@eq:dis-sqrt-n có các điều kiện, và mỗi điều kiện đều có thể không thỏa mãn. Các sự kiện phải độc lập với tốc độ không đổi. Một nguồn phân rã trong lúc đếm, hay một đợt mưa tia vũ trụ, phá vỡ điều này. Ống đếm phải bỏ sót ít sự kiện. Một ống đếm bị chết một thời gian sau mỗi tiếng tách sẽ mất nhiều sự kiện hơn ở tốc độ cao. Con số phải là một số đếm sự kiện, không phải một số đọc đã nhân hệ số. Một màn hiển thị cho 10 lần số tiếng tách có $u = 10\sqrt{N_\mathrm{clicks}}$, không phải căn bậc hai của con số hiển thị. Và $N$ không được nhỏ. Một số đếm bằng 0 không có nghĩa là $u = 0$, và dưới khoảng 10 số đếm, căn bậc hai của số đếm chỉ là một ước lượng thô của căn bậc hai của $\mu$.

@fig:dis-variance-mean kiểm tra @eq:dis-poisson-variance bằng mô phỏng. Với nhiều tốc độ, nó vẽ phương sai thực nghiệm của các số đếm trong 100 khoảng thời gian theo giá trị trung bình của chúng. Các điểm nằm dọc theo đường thẳng trên đó hai đại lượng bằng nhau.

::: figure fig:dis-variance-mean {fig=f2-04-variance-mean width=0.8}
Các lượt đếm mô phỏng với mười hai tốc độ, từ giá trị trung bình 0,5 đến 200 số đếm mỗi khoảng thời gian. Hình vẽ phương sai thực nghiệm của các số đếm trong 100 khoảng thời gian theo giá trị trung bình của chúng, trên các trục logarit. Các chấm tản quanh đường thẳng trên đó phương sai bằng giá trị trung bình, khoảng $\sqrt{2/99} = 14$ phần trăm ở các giá trị trung bình lớn, và nhiều hơn ở các giá trị nhỏ.
:::

::: example ex:dis-400-counts (Một số đếm và một tốc độ)
Một ống đếm ghi được 400 số đếm trong 100 s ở gần một nguồn. Tìm độ bất định chuẩn của số đếm, và tốc độ đếm cùng độ bất định chuẩn của nó.

*Ước lượng.* Căn bậc hai của 400 là 20, tức 5 phần trăm.

*Giải.* Theo @eq:dis-sqrt-n, $u(N) = \sqrt{400} = 20$. Tốc độ là $R = N/t = 400/\qty{100}{s} = \qty{4.00}{s^{-1}}$, với $u(R) = u(N)/t = \qty{0.20}{s^{-1}}$, vì thời gian được biết tốt hơn nhiều so với số đếm.

*Kiểm tra.* Độ bất định tương đối của tốc độ bằng độ bất định tương đối của số đếm, 5 phần trăm. Lặp lại lần đếm 100 s sẽ cho các số đếm tản ra khoảng 20.
:::

## Phông

Một ống đếm vẫn kêu tách ngay cả khi không có nguồn. **Số đếm phông** là số đếm mà nó ghi được khi nguồn đã được lấy đi, ở cùng chỗ và với cùng các thiết lập. Để tìm tốc độ do nguồn gây ra, hãy đếm khi có nguồn trong thời gian $t_\mathrm{s}$, được $N_\mathrm{s}$, và khi không có nguồn trong thời gian $t_\mathrm{b}$, được $N_\mathrm{b}$. Tốc độ ròng, tức tốc độ đã trừ phông, và độ bất định chuẩn của nó là
$$ R = \frac{N_\mathrm{s}}{t_\mathrm{s}} - \frac{N_\mathrm{b}}{t_\mathrm{b}} , \qquad u(R) = \sqrt{\frac{N_\mathrm{s}}{t_\mathrm{s}^2} + \frac{N_\mathrm{b}}{t_\mathrm{b}^2}} . $$ {#eq:dis-net-rate}
Các phương sai cộng lại vì hai số đếm độc lập; phông trong lần đếm thứ nhất không gồm cùng các sự kiện như phông trong lần đếm thứ hai. Phông cũng phải không đổi giữa hai lần đếm.

::: example ex:dis-background (Muối thay thế)
Một ống đếm Geiger rẻ tiền đặt trên một túi muối thay thế, phần lớn là kali clorua. Nó ghi được 540 số đếm trong 300 s. Ở xa túi muối, nó ghi được 300 số đếm trong 600 s. Tìm tốc độ ròng từ muối và độ bất định chuẩn của nó.

*Ước lượng.* Các tốc độ là 1,8 và 0,5 lần mỗi giây, nên tốc độ ròng khoảng 1,3 lần mỗi giây.

*Giải.* Theo @eq:dis-net-rate, $R = 540/\qty{300}{s} - 300/\qty{600}{s} = \qty{1.30}{s^{-1}}$. Hai số hạng của phương sai là $540/(\qty{300}{s})^2 = \qty{0.00600}{s^{-2}}$ và $300/(\qty{600}{s})^2 = \qty{0.000833}{s^{-2}}$, nên $u(R) = \qty{0.083}{s^{-1}}$. Kết quả là $R = \qty{1.30(8)}{s^{-1}}$.

*Kiểm tra.* Lần đếm có nguồn đóng góp phần lớn độ bất định. Một lần đếm phông lâu hơn sẽ hầu như không giúp được gì; một lần đếm lâu hơn trên muối thì có.
:::

::: example ex:dis-count-time (Đếm trong bao lâu)
Với ống đếm đặt trên muối, tốc độ là 1,8 lần mỗi giây. Bạn phải đếm trong bao lâu để biết số đếm đến 1 phần trăm?

*Ước lượng.* Một phần trăm cần $1/\sqrt{N} = 0{,}01$, nên $N = 10\,000$ số đếm.

*Giải.* Ở $\qty{1.8}{s^{-1}}$, 10 000 số đếm mất $10\,000/\qty{1.8}{s^{-1}} = \qty{5600}{s}$, khoảng 93 phút.

*Kiểm tra.* Mỗi lần độ bất định giảm mười lần thì tốn thời gian gấp trăm lần. Tốc độ ròng còn cần lâu hơn nữa, vì phông thêm phương sai của riêng nó.
:::
