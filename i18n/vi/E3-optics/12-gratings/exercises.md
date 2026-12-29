---
title: Bài tập
source: content/E3-optics/12-gratings/exercises.md
source_hash: "19de7df8"
translator: agent
reviewed_by: ""
---

## Phương trình cách tử

::: exercise exr:grt-wall {level=1 kind=computation}
Một laser lục \qty{532}{nm} chiếu vuông góc lên một cách tử. Một bức tường đặt sau cách tử \qty{1.50}{m}, vuông góc với chùm tia. @fig:grt-exr-wall cho thấy các chấm sáng trên tường. (a) Từ các chấm bậc một, tìm chu kì của cách tử và số vạch trên milimét của nó. (b) Kiểm tra kết quả bằng các chấm bậc hai. (c) Các chấm bậc ba sẽ rơi vào đâu trên tường, và có bậc bốn không?

::: figure fig:grt-exr-wall {fig=e3-12-exr-wall width=0.9}
Nhìn từ trên xuống: một laser lục, một cách tử, và một bức tường đặt sau cách tử \qty{1.50}{m}. Các chấm trên tường nằm ở 0, $\pm\qty{414}{mm}$ và $\pm\qty{943}{mm}$ tính từ chùm tia đi thẳng.
:::
:::

::: exercise exr:grt-oblique {level=2 kind=computation}
Ánh sáng lục \qty{532}{nm} tới một cách tử 1200 vạch trên milimét dưới góc $\theta_\mathrm{i} = 40^\circ$. (a) Tìm hướng của mọi bậc ra khỏi cách tử truyền qua. (b) Với góc tới nào thì bậc $-1$ ra dọc theo pháp tuyến? (c) Giờ cách tử là một gương. Với góc tới nào thì bậc $-1$ quay thẳng ngược lại dọc theo chùm tới?
:::

::: exercise exr:grt-missing {level=2 kind=derivation}
Một cách tử có sáu khe, mỗi khe rộng một phần ba chu kì, $a = d/3$, và ánh sáng tới vuông góc. (a) Những bậc nào bị khuyết? (b) Tìm độ rọi năng lượng của bậc 1 và bậc 2 theo tỉ lệ so với bậc 0. (c) Giữa bậc 0 và bậc 1 có bao nhiêu điểm không và bao nhiêu cực đại phụ? (d) Chu kì là \qty{1.50}{\micro m}. Trong ánh sáng \qty{532}{nm}, có bao nhiêu bậc ra khỏi cách tử?
:::

::: exercise exr:grt-peak-shape {level=3 kind=derivation}
Gần một cực đại chính, đặt $\phi = 2\pi m + \psi$ vào thừa số mạng của @eq:grt-pattern, với $\psi$ nhỏ. (a) Chứng tỏ rằng thừa số trở thành $[\sin(N\psi/2)/(N\psi/2)]^2$, tức là ảnh nhiễu xạ của một khe rộng. (b) Hàm $(\sin u/u)^2$ giảm còn một nửa tại $u = 1{,}392$. Tìm độ rộng toàn phần ở nửa chiều cao của bậc, theo $\psi$ và theo $\sin\theta$. (c) So sánh độ rộng đó với nửa độ rộng $\lambda/(Nd)$ tính từ đỉnh tới điểm không đầu tiên.
:::

## Độ tán sắc và năng suất phân giải

::: exercise exr:grt-dispersion-camera {level=1 kind=computation}
Một cách tử 1200 vạch trên milimét được chiếu vuông góc và dùng ở bậc một gần \qty{500}{nm}. Một ống kính máy ảnh \qty{50}{mm} tạo ảnh quang phổ trên một cảm biến có điểm ảnh rộng \qty{5.0}{\micro m}. (a) Tìm độ tán sắc góc. (b) Tìm xem mỗi nanômét chiếm bao nhiêu micrômét trên cảm biến. (c) Tìm xem một điểm ảnh chiếm bao nhiêu nanômét.
:::

::: exercise exr:grt-deuterium {level=2 kind=computation}
Vạch đỏ của hiđrô, vạch H-alpha, nằm ở \qty{656.279}{nm} trong không khí. Cùng vạch đó của đơteri ngắn hơn \qty{0.179}{nm}, vì hạt nhân đơteri nặng gấp đôi. (a) Tìm năng suất phân giải cần để tách hai vạch. (b) Ở bước sóng này, với ánh sáng tới vuông góc, cách tử 1200 vạch trên milimét có những bậc nào? Phải chiếu sáng một phần cách tử rộng bao nhiêu? (c) Trả lời lại câu (b) cho cách tử 300 vạch trên milimét ở bậc ba.
:::

::: exercise exr:grt-echelle {level=2 kind=computation}
Cách tử echelle là một cách tử blaze thưa vạch, dùng ở bậc cao. Một cách tử echelle có 79 vạch trên milimét và góc blaze $63{,}4^\circ$, được dùng trong cách bố trí Littrow (@fig:grt-exr-echelle). (a) Tìm bậc có bước sóng blaze gần \qty{589}{nm} nhất, và bước sóng blaze đó. (b) Tìm khoảng phổ tự do ở đó. (c) Ánh sáng phủ \qty{50}{mm} của cách tử. Tìm năng suất phân giải và bước nhỏ nhất mà cách tử phân giải được. (d) Giải thích vì sao cách tử echelle cần một cách tử thứ hai hoặc một lăng kính trải ánh sáng theo phương vuông góc.

::: figure fig:grt-exr-echelle {fig=e3-12-exr-echelle width=0.8}
Cách tử echelle trong cách bố trí Littrow, hình phác không theo tỉ lệ. Các mặt rãnh dốc, nghiêng $63{,}4^\circ$, quay về phía chùm tới, và ánh sáng có bước sóng blaze quay thẳng ngược lại. Các rãnh cách nhau \qty{12.7}{\micro m}.
:::
:::

::: exercise exr:grt-etalon-grating {level=3 kind=context}
Etalon của @ex:fpi-etalon-5mm, với hai gương cách nhau \qty{5.00}{mm}, có khoảng phổ tự do \qty{0.0347}{nm} gần \qty{589}{nm}. Trước hết, một cách tử phải cho biết một vạch thuộc về đỉnh nào của etalon. (a) Giải thích vì sao cách tử phải phân giải được những bước nhỏ hơn khoảng phổ tự do của etalon. (b) Tìm năng suất phân giải cần thiết, và so sánh nó với bậc của etalon. (c) Phải chiếu sáng một phần rộng bao nhiêu của cách tử 1200 vạch trên milimét ở bậc một?
:::

::: exercise exr:grt-blaze-range {level=3 kind=derivation}
Trong cách bố trí Littrow ở góc blaze, qua mỗi chu kì đường đi tới và về của ánh sáng tăng thêm $2d\sin\theta_\mathrm{B} = \lambda_\mathrm{B}$. Trong một mô hình đơn giản, trên mỗi chu kì cách tử nhân trường với pha $e^{i2\pi\alpha x/d}$, với $\alpha = \lambda_\mathrm{B}/\lambda$. (a) Chứng tỏ rằng phần ánh sáng ở bậc $m$ là $\eta_m = [\sin(\pi(m - \alpha))/(\pi(m - \alpha))]^2$. (b) Chứng tỏ rằng tại $\lambda = \lambda_\mathrm{B}$, toàn bộ ánh sáng đi vào bậc 1. (c) Tìm hai bước sóng tại đó $\eta_1 = 1/2$.
:::

## Rãnh ghi là cách tử

::: exercise exr:grt-cd-spots {level=1 kind=computation}
Một bút laser đỏ \qty{650}{nm} chiếu qua lỗ trên một tấm bìa A4 dài \qty{297}{mm}, vuông góc lên một đĩa CD cách bìa \qty{75}{mm}. (a) Trên tấm bìa, hai chấm bậc một cách nhau bao xa, và hai chấm bậc hai cách nhau bao xa? (b) Cả bốn chấm có nằm vừa trên tấm bìa không? (c) Tấm bìa được dời ra cách đĩa \qty{150}{mm}. Những chấm nào vẫn còn nằm trên bìa?
:::

::: exercise exr:grt-bluray {level=2 kind=context}
Đĩa Blu-ray có các rãnh ghi cách nhau \qty{0.32}{\micro m}. (a) Chứng tỏ rằng bút laser tím \qty{405}{nm}, chiếu vuông góc, không cho bậc một nào ra khỏi đĩa. (b) Với những góc tới nào thì ánh sáng này có bậc $-1$? (c) Tìm bước sóng dài nhất mà đĩa Blu-ray có thể gửi vào một bậc một nào đó. (d) Dưới ngọn đèn, đĩa Blu-ray chỉ cho thấy màu khi bạn nhìn xiên, từ gần hướng của đèn. Giải thích vì sao.
:::

::: exercise exr:grt-disc-colour {level=2 kind=context}
Một ngọn đèn đặt thẳng phía trên một đĩa CD trên bàn. Bạn nhìn đĩa dưới góc $\theta$ so với pháp tuyến của nó (@fig:grt-exr-disc). (a) Những bước sóng nào tới mắt bạn tại $\theta = 25^\circ$, $40^\circ$ và $60^\circ$? (b) Bạn thấy màu gì theo mỗi hướng? (c) Đĩa DVD cho thấy màu gì ở $40^\circ$?

::: figure fig:grt-exr-disc {fig=e3-12-exr-disc width=0.8}
Một ngọn đèn đặt thẳng phía trên một đĩa CD trên bàn, và một con mắt nhìn đĩa dưới góc $\theta$ so với pháp tuyến. Các rãnh ghi chạy vuông góc với trang giấy.
:::
:::

::: exercise exr:grt-green-pitch {level=3 kind=context}
Làm lại phép đo của @ex:grt-dvd-pitch với bút laser lục \qty{532}{nm}, chính xác tới \qty{1}{nm}, và kết quả $d = \qty{741}{nm}$. Đọc $L$ và $X$ chính xác tới \qty{1}{mm}. (a) Tìm vị trí các chấm và độ bất định của $d$ khi tấm bìa ở cách \qty{75}{mm}. (b) Các chấm phải nằm cách hai đầu tấm bìa A4 dài \qty{297}{mm} ít nhất \qty{3}{mm}, với lỗ ở giữa bìa. Tìm khoảng cách $L$ lớn nhất còn giữ được các chấm trên bìa. (c) Tìm độ bất định của $d$ ở khoảng cách đó. Giờ nguồn sai số nào lớn nhất?
:::
