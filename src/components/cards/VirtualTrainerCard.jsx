import { Dumbbell, Play, Clock, Target, TrendingUp, Award } from 'lucide-react';
import { useState } from 'react';

const VirtualTrainerCard = () => {
  const [selectedWorkout, setSelectedWorkout] = useState('strength');
  const [workoutActive, setWorkoutActive] = useState(false);
  const [currentExercise, setCurrentExercise] = useState(0);
  const [timer, setTimer] = useState(0);

  const workoutTypes = [
    { id: 'strength', name: 'Strength', icon: '💪', color: 'from-blue-500 to-blue-600' },
    { id: 'cardio', name: 'Cardio', icon: '🏃', color: 'from-red-500 to-red-600' },
    { id: 'flexibility', name: 'Flexibility', icon: '🧘', color: 'from-purple-500 to-purple-600' },
    { id: 'hiit', name: 'HIIT', icon: '⚡', color: 'from-orange-500 to-orange-600' }
  ];

  const workouts = {
    strength: [
      { name: 'Push-ups', duration: 45, reps: 15, rest: 15, difficulty: 'Medium' },
      { name: 'Squats', duration: 60, reps: 20, rest: 15, difficulty: 'Easy' },
      { name: 'Plank', duration: 30, reps: 1, rest: 20, difficulty: 'Hard' },
      { name: 'Lunges', duration: 45, reps: 12, rest: 15, difficulty: 'Medium' }
    ],
    cardio: [
      { name: 'Jumping Jacks', duration: 30, reps: 30, rest: 10, difficulty: 'Easy' },
      { name: 'High Knees', duration: 30, reps: 40, rest: 10, difficulty: 'Medium' },
      { name: 'Burpees', duration: 45, reps: 10, rest: 20, difficulty: 'Hard' },
      { name: 'Mountain Climbers', duration: 30, reps: 20, rest: 15, difficulty: 'Medium' }
    ],
    flexibility: [
      { name: 'Cat-Cow Stretch', duration: 60, reps: 10, rest: 10, difficulty: 'Easy' },
      { name: 'Child\'s Pose', duration: 45, reps: 1, rest: 15, difficulty: 'Easy' },
      { name: 'Downward Dog', duration: 60, reps: 1, rest: 15, difficulty: 'Medium' },
      { name: 'Cobra Stretch', duration: 30, reps: 1, rest: 10, difficulty: 'Easy' }
    ],
    hiit: [
      { name: 'Sprint Intervals', duration: 20, reps: 8, rest: 10, difficulty: 'Hard' },
      { name: 'Box Jumps', duration: 30, reps: 12, rest: 15, difficulty: 'Hard' },
      { name: 'Battle Ropes', duration: 30, reps: 3, rest: 20, difficulty: 'Hard' },
      { name: 'Sled Push', duration: 45, reps: 5, rest: 30, difficulty: 'Hard' }
    ]
  };

  const getDifficultyColor = (difficulty) => {
    const colors = {
      Easy: 'badge badge--success',
      Medium: 'badge badge--warning',
      Hard: 'badge badge--danger'
    };
    return colors[difficulty] || 'badge';
  };

  const currentWorkout = workouts[selectedWorkout];
  const currentExerciseData = currentWorkout[currentExercise];

  return (
    <div className="card">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div className="flex items-center space-x-3">
          <div className="p-2 bg-secondary/10 rounded-theme">
            <Dumbbell className="w-6 h-6 text-secondary" />
          </div>
          <div>
            <h2 className="text-xl font-bold text-text-primary">Virtual Trainer</h2>
            <p className="text-text-secondary text-sm">AI-powered workout guidance</p>
          </div>
        </div>
        <button className="btn btn--secondary">
          Start Session
        </button>
      </div>

      {/* Workout Type Selector */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
        {workoutTypes.map((type) => (
          <button
            key={type.id}
            onClick={() => setSelectedWorkout(type.id)}
            className={`p-3 rounded-theme border-2 transition-theme ${
              selectedWorkout === type.id
                ? 'border-secondary bg-secondary/10'
                : 'border-surface-border hover:border-surface-border-hover bg-surface'
            }`}
          >
            <div className="text-2xl mb-1">{type.icon}</div>
            <div className="text-sm font-medium text-text-primary">{type.name}</div>
          </button>
        ))}
      </div>

      {/* Current Exercise Display */}
      {currentExerciseData && (
        <div className="bg-surface rounded-theme p-4">
          <div className="flex items-center justify-between mb-3">
            <h3 className="font-semibold text-text-primary">Current Exercise</h3>
            <span className={`${getDifficultyColor(currentExerciseData.difficulty)}`}>
              {currentExerciseData.difficulty}
            </span>
          </div>
          <div className="text-lg font-bold text-text-primary mb-2">{currentExerciseData.name}</div>
          <div className="flex items-center space-x-4 text-sm text-text-secondary mb-3">
            <div className="flex items-center space-x-1">
              <Clock className="w-4 h-4" />
              <span>{currentExerciseData.duration}s</span>
            </div>
            <div className="flex items-center space-x-1">
              <Target className="w-4 h-4" />
              <span>{currentExerciseData.reps} reps</span>
            </div>
          </div>
          <div className="w-full bg-surface-border rounded-full h-2 mb-3">
            <div className="bg-secondary h-2 rounded-full transition-theme" style={{ width: '45%' }}></div>
          </div>
          <div className="text-center text-2xl font-bold text-secondary mb-3">00:{timer.toString().padStart(2, '0')}</div>
        </div>
      )}

      {/* Control Buttons */}
      <div className="flex space-x-3">
        <button
          onClick={() => setWorkoutActive(!workoutActive)}
          className={`flex-1 py-3 rounded-theme font-medium transition-theme ${
            workoutActive
              ? 'bg-danger hover:bg-danger/90 text-on-danger'
              : 'bg-success hover:bg-success/90 text-on-success'
          }`}
        >
          <div className="flex items-center justify-center space-x-2">
            <Play className="w-5 h-5" />
            <span>{workoutActive ? 'Pause' : 'Start'}</span>
          </div>
        </button>
        <button className="btn btn--ghost">
          Skip
        </button>
      </div>

      {/* Exercise List */}
      <div className="space-y-3">
        <h3 className="font-semibold text-text-primary">Today's Workout</h3>
        <div className="space-y-2">
          {currentWorkout.map((exercise, index) => (
            <div
              key={index}
              className={`p-3 rounded-theme border transition-theme ${
                index === currentExercise
                  ? 'border-secondary bg-secondary/10'
                  : 'border-surface-border bg-surface'
              }`}
            >
              <div className="flex items-center justify-between">
                <div>
                  <div className="font-medium text-text-primary">{exercise.name}</div>
                  <div className="text-sm text-text-secondary">
                    {exercise.duration}s • {exercise.reps} reps • {exercise.rest}s rest
                  </div>
                </div>
                <span className={`${getDifficultyColor(exercise.difficulty)}`}>
                  {exercise.difficulty}
                </span>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Stats Section */}
      <div className="grid grid-cols-3 gap-4 pt-4 border-t border-surface-border">
        <div className="text-center">
          <div className="flex items-center justify-center mb-1">
            <TrendingUp className="w-5 h-5 text-primary" />
          </div>
          <div className="text-lg font-bold text-text-primary">12</div>
          <div className="text-xs text-text-secondary">Workouts</div>
        </div>
        <div className="text-center">
          <div className="flex items-center justify-center mb-1">
            <Clock className="w-5 h-5 text-success" />
          </div>
          <div className="text-lg font-bold text-text-primary">4.2h</div>
          <div className="text-xs text-text-secondary">This Week</div>
        </div>
        <div className="text-center">
          <div className="flex items-center justify-center mb-1">
            <Award className="w-5 h-5 text-accent" />
          </div>
          <div className="text-lg font-bold text-text-primary">850</div>
          <div className="text-xs text-text-secondary">Calories</div>
        </div>
      </div>
    </div>
  );
};

export default VirtualTrainerCard;