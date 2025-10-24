import React, { useState, useEffect } from 'react';

const WhyJoinKawkawTrack = () => {
  const [currentCard, setCurrentCard] = useState(0);
  const [isLoading, setIsLoading] = useState(false);
  const [formData, setFormData] = useState({
    email: '',
    planId: 'basic',
    billingCycle: 'monthly'
  });
  const [toast, setToast] = useState({ show: false, message: '', type: '' });
  const [isSubmitted, setIsSubmitted] = useState(false);

  const totalCards = 5;

  // Auto-slide functionality
  useEffect(() => {
    const interval = setInterval(() => {
      setCurrentCard(prev => (prev + 1) % totalCards);
    }, 4000);

    return () => clearInterval(interval);
  }, []);

  const goToCard = (index) => {
    setCurrentCard(index);
  };

  const nextCard = () => {
    setCurrentCard(prev => (prev + 1) % totalCards);
  };

  const prevCard = () => {
    setCurrentCard(prev => (prev - 1 + totalCards) % totalCards);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!formData.email || isSubmitted) return;

    setIsLoading(true);
    setToast({ show: false, message: '', type: '' });

    try {
      const response = await fetch('http://localhost:3000/api/register', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData),
      });

      if (response.ok) {
        setToast({ show: true, message: 'Welcome! Check your email.', type: 'success' });
        setIsSubmitted(true);
      } else {
        throw new Error('Registration failed');
      }
    } catch (error) {
      setToast({ show: true, message: 'Registration failed. Please try again.', type: 'error' });
    } finally {
      setIsLoading(false);
    }
  };

  const styles = {
    container: {
      position: 'relative',
      width: '100%',
      height: '100vh',
      overflow: 'hidden',
      fontFamily: '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif'
    },
    slideContainer: {
      display: 'flex',
      width: `${totalCards * 100}%`,
      height: '100%',
      transform: `translateX(-${currentCard * (100 / totalCards)}%)`,
      transition: 'transform 0.5s ease-in-out'
    },
    card: {
      width: `${100 / totalCards}%`,
      height: '100%',
      display: 'flex',
      flexDirection: 'column',
      justifyContent: 'center',
      alignItems: 'center',
      padding: '40px',
      background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
      color: 'white',
      position: 'relative'
    },
    cardContent: {
      maxWidth: '600px',
      textAlign: 'center',
      background: 'rgba(255, 255, 255, 0.95)',
      borderRadius: '20px',
      padding: '40px',
      boxShadow: '0 20px 40px rgba(0, 0, 0, 0.1)',
      color: '#333'
    },
    cardHeader: {
      background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
      color: 'white',
      padding: '20px',
      borderRadius: '15px 15px 0 0',
      margin: '-40px -40px 30px -40px',
      fontSize: '28px',
      fontWeight: '700'
    },
    bulletPoint: {
      display: 'flex',
      alignItems: 'center',
      margin: '20px 0',
      fontSize: '18px',
      color: '#555'
    },
    bulletIcon: {
      width: '24px',
      height: '24px',
      borderRadius: '50%',
      background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
      marginRight: '15px',
      display: 'flex',
      alignItems: 'center',
      justifyContent: 'center',
      color: 'white',
      fontSize: '14px',
      fontWeight: 'bold'
    },
    signupCard: {
      background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
      padding: '40px',
      display: 'flex',
      flexDirection: 'column',
      justifyContent: 'center',
      alignItems: 'center'
    },
    signupContent: {
      maxWidth: '800px',
      width: '100%'
    },
    toggle: {
      display: 'flex',
      background: 'rgba(255, 255, 255, 0.2)',
      borderRadius: '25px',
      padding: '4px',
      marginBottom: '30px',
      justifyContent: 'center'
    },
    toggleOption: {
      padding: '12px 30px',
      borderRadius: '20px',
      cursor: 'pointer',
      transition: 'all 0.3s ease',
      fontWeight: '600'
    },
    toggleActive: {
      background: 'white',
      color: '#667eea'
    },
    toggleInactive: {
      color: 'white'
    },
    pricingCards: {
      display: 'flex',
      gap: '20px',
      marginBottom: '30px',
      justifyContent: 'center'
    },
    pricingCard: {
      background: 'white',
      borderRadius: '15px',
      padding: '30px',
      color: '#333',
      cursor: 'pointer',
      transition: 'all 0.3s ease',
      minWidth: '280px',
      boxShadow: '0 10px 30px rgba(0, 0, 0, 0.1)'
    },
    pricingCardSelected: {
      transform: 'scale(1.05)',
      boxShadow: '0 15px 40px rgba(0, 0, 0, 0.2)',
      border: '3px solid #667eea'
    },
    pricingHeader: {
      fontSize: '24px',
      fontWeight: '700',
      marginBottom: '10px'
    },
    pricingPrice: {
      fontSize: '32px',
      fontWeight: '800',
      color: '#667eea',
      marginBottom: '20px'
    },
    featureList: {
      textAlign: 'left',
      fontSize: '14px',
      lineHeight: '1.6'
    },
    stickyBar: {
      position: 'fixed',
      bottom: '0',
      left: '0',
      right: '0',
      background: 'white',
      padding: '20px',
      boxShadow: '0 -5px 20px rgba(0, 0, 0, 0.1)',
      display: 'flex',
      gap: '15px',
      alignItems: 'center',
      justifyContent: 'center'
    },
    emailInput: {
      padding: '15px 20px',
      borderRadius: '10px',
      border: '2px solid #e0e0e0',
      fontSize: '16px',
      minWidth: '300px',
      outline: 'none'
    },
    ctaButton: {
      background: isSubmitted ? '#28a745' : '#667eea',
      color: 'white',
      border: 'none',
      padding: '15px 30px',
      borderRadius: '10px',
      fontSize: '16px',
      fontWeight: '600',
      cursor: isSubmitted ? 'default' : 'pointer',
      transition: 'all 0.3s ease',
      display: 'flex',
      alignItems: 'center',
      gap: '10px'
    },
    navigation: {
      position: 'absolute',
      bottom: '30px',
      left: '50%',
      transform: 'translateX(-50%)',
      display: 'flex',
      gap: '10px',
      zIndex: 10
    },
    navDot: {
      width: '12px',
      height: '12px',
      borderRadius: '50%',
      background: 'rgba(255, 255, 255, 0.5)',
      cursor: 'pointer',
      transition: 'all 0.3s ease'
    },
    navDotActive: {
      background: 'white',
      transform: 'scale(1.2)'
    },
    arrows: {
      position: 'absolute',
      top: '50%',
      transform: 'translateY(-50%)',
      background: 'rgba(255, 255, 255, 0.2)',
      border: 'none',
      color: 'white',
      fontSize: '24px',
      padding: '15px',
      borderRadius: '50%',
      cursor: 'pointer',
      transition: 'all 0.3s ease',
      zIndex: 10
    },
    leftArrow: {
      left: '30px'
    },
    rightArrow: {
      right: '30px'
    },
    toast: {
      position: 'fixed',
      top: '20px',
      right: '20px',
      padding: '15px 25px',
      borderRadius: '10px',
      color: 'white',
      fontWeight: '600',
      zIndex: 1000,
      transform: toast.show ? 'translateX(0)' : 'translateX(100%)',
      transition: 'transform 0.3s ease'
    },
    toastSuccess: {
      background: '#28a745'
    },
    toastError: {
      background: '#dc3545'
    },
    spinner: {
      width: '20px',
      height: '20px',
      border: '2px solid transparent',
      borderTop: '2px solid white',
      borderRadius: '50%',
      animation: 'spin 1s linear infinite'
    }
  };

  const cards = [
    {
      title: "Discover your true composition",
      bullets: [
        "1 included body-composition scan with detailed insights",
        "At-home blood-test kit (HSA/FSA approved)"
      ]
    },
    {
      title: "Turn insights into action",
      bullets: [
        "AI-powered nutrition plan + smart meal logging",
        "Custom workouts by leading experts with auto-scheduling"
      ]
    },
    {
      title: "Succeed with 24/7 coaching",
      bullets: [
        "Unlimited AI coach via SMS/WhatsApp",
        "Recovery & HRV tracking with Readiness Score"
      ]
    },
    {
      title: "Make smarter daily choices",
      bullets: [
        "Weekly exercise routines synced to your calendar",
        "Biomarker add-ons for deeper analysis"
      ]
    }
  ];

  return (
    <div style={styles.container}>
      <style jsx>{`
        @keyframes spin {
          0% { transform: rotate(0deg); }
          100% { transform: rotate(360deg); }
        }
      `}</style>

      <div style={styles.slideContainer}>
        {/* Cards 1-4 */}
        {cards.map((card, index) => (
          <div key={index} style={styles.card}>
            <div style={styles.cardContent}>
              <div style={styles.cardHeader}>
                {card.title}
              </div>
              {card.bullets.map((bullet, bulletIndex) => (
                <div key={bulletIndex} style={styles.bulletPoint}>
                  <div style={styles.bulletIcon}>✓</div>
                  {bullet}
                </div>
              ))}
            </div>
          </div>
        ))}

        {/* Card 5 - Signup */}
        <div style={styles.signupCard}>
          <div style={styles.signupContent}>
            <div style={styles.toggle}>
              <div
                style={{
                  ...styles.toggleOption,
                  ...(formData.billingCycle === 'monthly' ? styles.toggleActive : styles.toggleInactive)
                }}
                onClick={() => setFormData(prev => ({ ...prev, billingCycle: 'monthly' }))}
              >
                Monthly
              </div>
              <div
                style={{
                  ...styles.toggleOption,
                  ...(formData.billingCycle === 'annual' ? styles.toggleActive : styles.toggleInactive)
                }}
                onClick={() => setFormData(prev => ({ ...prev, billingCycle: 'annual' }))}
              >
                Annual
              </div>
            </div>

            <div style={styles.pricingCards}>
              <div
                style={{
                  ...styles.pricingCard,
                  ...(formData.planId === 'basic' ? styles.pricingCardSelected : {})
                }}
                onClick={() => setFormData(prev => ({ ...prev, planId: 'basic' }))}
              >
                <div style={styles.pricingHeader}>Basic</div>
                <div style={styles.pricingPrice}>
                  RM {formData.billingCycle === 'monthly' ? '30' : '300'}/
                  {formData.billingCycle === 'monthly' ? 'mo' : 'yr'}
                </div>
                <div style={styles.featureList}>
                  • Body composition scan<br/>
                  • Basic nutrition tracking<br/>
                  • Workout library access<br/>
                  • Progress tracking<br/>
                  • Community access
                </div>
              </div>

              <div
                style={{
                  ...styles.pricingCard,
                  ...(formData.planId === 'premium' ? styles.pricingCardSelected : {})
                }}
                onClick={() => setFormData(prev => ({ ...prev, planId: 'premium' }))}
              >
                <div style={styles.pricingHeader}>Premium</div>
                <div style={styles.pricingPrice}>
                  RM {formData.billingCycle === 'monthly' ? '60' : '600'}/
                  {formData.billingCycle === 'monthly' ? 'mo' : 'yr'}
                </div>
                <div style={styles.featureList}>
                  • Everything in Basic<br/>
                  • AI-powered meal planning<br/>
                  • 24/7 AI coaching<br/>
                  • Advanced biomarkers<br/>
                  • Custom workout plans<br/>
                  • HRV & recovery tracking
                </div>
              </div>
            </div>

            {toast.show && (
              <div style={{
                ...styles.toast,
                ...(toast.type === 'success' ? styles.toastSuccess : styles.toastError)
              }}>
                {toast.message}
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Navigation arrows */}
      <button
        style={{ ...styles.arrows, ...styles.leftArrow }}
        onClick={prevCard}
        onMouseEnter={(e) => e.target.style.background = 'rgba(255, 255, 255, 0.3)'}
        onMouseLeave={(e) => e.target.style.background = 'rgba(255, 255, 255, 0.2)'}
      >
        ←
      </button>
      <button
        style={{ ...styles.arrows, ...styles.rightArrow }}
        onClick={nextCard}
        onMouseEnter={(e) => e.target.style.background = 'rgba(255, 255, 255, 0.3)'}
        onMouseLeave={(e) => e.target.style.background = 'rgba(255, 255, 255, 0.2)'}
      >
        →
      </button>

      {/* Navigation dots */}
      <div style={styles.navigation}>
        {Array.from({ length: totalCards }).map((_, index) => (
          <div
            key={index}
            style={{
              ...styles.navDot,
              ...(currentCard === index ? styles.navDotActive : {})
            }}
            onClick={() => goToCard(index)}
          />
        ))}
      </div>

      {/* Sticky bottom bar - only show on signup card */}
      {currentCard === 4 && (
        <div style={styles.stickyBar}>
          <input
            type="email"
            placeholder="Enter your email address"
            value={formData.email}
            onChange={(e) => setFormData(prev => ({ ...prev, email: e.target.value }))}
            style={styles.emailInput}
            disabled={isSubmitted}
          />
          <button
            onClick={handleSubmit}
            disabled={!formData.email || isLoading || isSubmitted}
            style={{
              ...styles.ctaButton,
              opacity: (!formData.email || isLoading) && !isSubmitted ? 0.6 : 1
            }}
          >
            {isLoading && <div style={styles.spinner}></div>}
            {isSubmitted ? 'Welcome!' : 'Start 7-Day Free Trial'}
          </button>
        </div>
      )}
    </div>
  );
};

export default WhyJoinKawkawTrack;